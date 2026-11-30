"""Stage candidate 30 from verified immutable package inputs."""
import json
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

qa = Path(__file__).resolve().parent
baseline = qa.with_name("qa-mainline064-run30")
source = qa / "source"
evidence = qa / "evidence"
sys.path.insert(0, str(source / "tools"))

from coop_suite import canonical, load_manifest, read_lock, sha256
from package_inventory import staged_inventory
from runtime_protocol import require_runtime_protocol, required_feature_mask
import launcher_provenance as provenance


def read(path):
    return json.loads(path.read_bytes())


def attach(origin, target):
    assert origin.is_file() and not origin.is_symlink(), origin
    target.parent.mkdir(parents=True, exist_ok=True)
    os.link(origin, target)


assert (qa/".codcoop-qa-owned").read_text().strip() == "CoDCoop mainline064 integrated candidate run31"
snapshot = read(evidence/"source-files.json")
for name, expected in snapshot.items():
    assert sha256(source/name)==expected, name
base_result = read(baseline/"evidence/integrated-package-result.json")
new_result = read(evidence/"source-commit.json")
assert base_result["commit"] == new_result["package_base"]
assert new_result["changed_package_files"] == ["tools/build-launcher.py"]
manifest = read(source/"content/variants.json")
graph = provenance.load(source/"build/launcher-source-graph.json")
provenance.assert_sources(source, graph)
prefix = Path(os.environ["WINEPREFIX"])
runtime = qa.with_name("qa-mainline064-run22")/"runtime"
require_runtime_protocol(runtime, manifest["protocol"], prefix, required_feature_mask(manifest))
report = {"candidate":31, "baseline":30, "commit":new_result["commit"],
          "launcher_graph":provenance.digest(graph), "platforms":{}}
launch_prefix = "coop/launcher/"
lock_name = "coop/runtime-lock.json"
for platform, build_dir in (("linux","launcher"),("windows","launcher-win")):
    original = baseline/f"suite-{platform}"
    base_manifest, base_mhash = load_manifest(original)
    base_lock = read_lock(original,base_manifest,base_mhash)
    assert base_lock == read(baseline/f"evidence/runtime-lock-{platform}.json")
    base_files = staged_inventory(original,base_manifest,base_lock)
    bundle = source/"build"/build_dir/"CoD-Coop-Launcher"
    launcher = provenance.require_launcher(bundle,graph,manifest["protocol"],required_feature_mask(manifest),prefix)
    files = {k:v for k,v in base_lock["files"].items() if not k.startswith(launch_prefix)}
    assert base_manifest == manifest
    with TemporaryDirectory(dir=qa,prefix="stage-run31.") as temporary:
        stage = Path(temporary)/"suite"
        for name in sorted(base_files):
            if not name.startswith(launch_prefix) and name != lock_name:
                attach(original/name,stage/name)
        for path in sorted(bundle.rglob("*")):
            origin=path.resolve(strict=True)
            assert origin.is_relative_to(bundle.resolve()), path
            if path.is_file():
                name=launch_prefix+path.relative_to(bundle).as_posix()
                attach(origin,stage/name)
                files[name]=sha256(origin)
            elif path.is_symlink():
                raise ValueError(f"Unregistered launcher link: {path}")
        new_lock = dict(base_lock,files=files)
        (stage/lock_name).write_bytes(canonical(new_lock)+b"\n")
        current, current_hash = load_manifest(stage)
        assert current == manifest
        verified = staged_inventory(stage,current,read_lock(stage,current,current_hash))
        old_shared = {name:sha for name,sha in base_files.items()
                      if not name.startswith(launch_prefix) and name!=lock_name}
        new_shared = {name:sha for name,sha in verified.items()
                      if not name.startswith(launch_prefix) and name!=lock_name}
        assert set(old_shared)==set(new_shared)
        changes = sorted(name for name,sha in old_shared.items() if new_shared[name]!=sha)
        assert not changes, changes
        target=qa/f"suite-{platform}"
        assert not target.exists()
        stage.rename(target)
    attach(target/lock_name,evidence/f"runtime-lock-{platform}.json")
    report["platforms"][platform]={"shared_changes":changes,"staged_regular_files":len(verified),"launcher":launcher}
(evidence/"stage-verification.json").write_bytes(canonical(report)+b"\n")
