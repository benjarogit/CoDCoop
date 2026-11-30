"""Link candidate 31 checksums, launcher rebuilds, and completed package checks."""
from hashlib import file_digest
import json
from pathlib import Path
import subprocess

run = Path(__file__).resolve().parent
evidence = run / "evidence"
installers = run / "installers"
baseline = run.with_name("qa-mainline064-run30") / "evidence"


def load(path):
    return json.loads(path.read_text())


def sha256(path):
    with path.open("rb") as stream:
        return file_digest(stream, "sha256").hexdigest()


def accepted(exit_file, report, fields):
    path = evidence / exit_file
    if not path.is_file():
        return "pending"
    if path.read_text().strip() != "0":
        return "failed"
    result = load(evidence / report)
    for key, value in fields.items():
        assert result[key] == value, (report, key)
    return "passed"


source = load(evidence / "source-commit.json")
commit = source["commit"]
assert commit == subprocess.check_output(
    ["git", "-C", str(run.parents[1]), "rev-parse", "release/0.6.4-candidate31-build"],
    text=True).strip()
assert (evidence / "package-driver.exit").read_text().strip() == "0"
stage = load(evidence / "stage-verification.json")
rebuild = load(evidence / "launcher-rebuild/result.json")
package = load(evidence / "package-content.json")
assert stage["commit"] == rebuild["commit"] == package["commit"] == commit
assert stage["candidate"] == rebuild["candidate"] == package["candidate"] == 31
assert rebuild["passed"] and rebuild["temporary_removed"]
assert package["archive_runtime_inventories_exact"] and package["exact_runtime_digests_verified"]
assert package["suite_version"] == "0.6.4"
abi = load(evidence / "linux-setup-abi.json")
assert abi["ok"] and not abi["violations"] and abi["maximum_allowed"] == "2.35"
previous = load(baseline / "integrated-package-result.json")
assert previous["commit"] == source["package_base"]

artifacts = {}
for line in (installers / "SHA256SUMS").read_text().splitlines():
    digest, name = line.split(maxsplit=1)
    assert name in previous["artifacts"] and name not in artifacts
    path = installers / name
    assert sha256(path) == digest
    artifacts[name] = {"sha256": digest, "bytes": path.stat().st_size}
assert artifacts.keys() == previous["artifacts"].keys()
assert artifacts["CoDUO-YAP-633d5517-source.zip"]["sha256"] == package["yap_source_archive_sha256"]

runtime = {}
for platform in ("linux", "windows"):
    details = stage["platforms"][platform]
    assert not details["shared_changes"]
    graph = stage["launcher_graph"]
    assert details["launcher"]["actual"]["source_graph_sha256"] == graph
    executable = details["launcher"]["executable_sha256"]
    comparison = rebuild["platforms"][platform]
    assert comparison["byte_identical"]
    assert comparison["expected_executable_sha256"] == comparison["actual_executable_sha256"] == executable
    lock_path = evidence / f"runtime-lock-{platform}.json"
    lock = load(lock_path)
    assert lock["suite_version"] == package["suite_version"]
    runtime[platform] = {
        "launcher_sha256": executable, "runtime_lock_sha256": sha256(lock_path),
        "locked_files": len(lock["files"]), "reproduced_launcher_files": comparison["bundled_files"],
    }

verification = {
    "linux_lifecycle": accepted("linux-lifecycle-run2.exit", "linux-lifecycle-run2/linux-uninstall-package-result.json",
                                {"ok": True, "completed_transactions_uninstalled": 2, "managed_menu_and_icon_removed": True}),
    "windows_lifecycle": accepted("windows-package-qa.exit", "windows-installed-lifecycle.json",
                                  {"ok": True, "temporaryRemoved": True, "originalShortcutRestored": True,
                                   "setupSha": artifacts["Install-CoD-Coop.exe"]["sha256"]}),
}
if verification["linux_lifecycle"] == "passed":
    video = load(evidence / "linux-lifecycle-run2/linux-installed-fullscreen/result.json")
    assert video["ok"] and video["requested_mode_in_renderer"] and video["normal_exit"]
    assert video["graph"] == stage["launcher_graph"] and video["mode"] == "1920x1080"
result = {
    "candidate": 31, "commit": commit, "package_base": source["package_base"],
    "package_contents_verified": True, "launcher_graph": stage["launcher_graph"],
    "artifacts": artifacts, "runtime": runtime, "installed_acceptance": verification,
}
receipt = evidence / "integrated-package-result.json"
temporary = receipt.with_suffix(".new")
temporary.write_text(json.dumps(result, indent=2) + "\n")
temporary.replace(receipt)
print(json.dumps(verification))
