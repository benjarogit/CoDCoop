"""Build both candidate launchers in fresh directories and compare pinned bytes."""
from hashlib import file_digest
import json
import os
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory

q=Path(__file__).resolve().parent
repo=q.parents[1]
e=q/"evidence/launcher-rebuild"
e.mkdir()
assert (q/".codcoop-qa-owned").read_text().strip()=="CoDCoop mainline064 integrated candidate run31"
commit=json.loads((q/"evidence/source-commit.json").read_text())["commit"]
assert subprocess.check_output(["git","rev-parse","release/0.6.4-candidate31-build"],text=True).strip()==commit
assert (q/"evidence/launcher-driver.exit").read_text().strip()=="0"
manifest=json.loads((q/"evidence/source-files.json").read_text())
compared={}
report={"candidate":31,"commit":commit,"platforms":compared}

def digest(path):
    with path.open("rb") as stream:
        return file_digest(stream,"sha256").hexdigest()

def run(command,name,**kwargs):
    with (e/(name+".log")).open("w") as log:
        subprocess.run(command,stdout=log,stderr=log,check=True,**kwargs)

image=(repo/"run/qa-release064-run2/evidence/linux-builder-image.txt").read_text().strip()
scratch=None
try:
    with TemporaryDirectory(dir=q,prefix="independent-launcher-rebuild-run31.") as path, TemporaryDirectory(prefix="codcoop-launcher-rebuild-wine31.") as wine:
        scratch=Path(path)
        source=scratch/"source"
        for name,expected in manifest.items():
            original=q/"source"/name
            assert original.is_file() and not original.is_symlink() and digest(original)==expected, name
            dest=source/name
            dest.parent.mkdir(parents=True,exist_ok=True)
            os.link(original,dest)
        graph="build/launcher-source-graph.json"
        path=source/graph
        path.parent.mkdir()
        shutil.copy2(q/"source"/graph,path)
        run(["docker","run","--rm","--network","none","--user",f"{os.getuid()}:{os.getgid()}",
             "-e","PYINSTALLER_CONFIG_DIR=/work/container-cache/pyinstaller","-e","XDG_CACHE_HOME=/work/container-cache",
             "-e","QT_QPA_PLATFORM=offscreen","-e","LANG=C.UTF-8","-v",f"{scratch}:/work","-w","/work/source",
             image,"/opt/coop-gui/bin/python","tools/build-launcher.py","--source-graph",graph],
            "build-linux",timeout=360)
        env=dict(os.environ,WINEPREFIX=str(Path(wine)/"prefix"),WINEDEBUG="-all",
                 WINEDLLOVERRIDES="mscoree=;mshtml=",LIBGL_ALWAYS_SOFTWARE="1",LP_NUM_THREADS="2")
        try:
            run(["xvfb-run","-a","wine",str(repo/"run/windows-python-dev6/python.exe"),"tools/build-launcher.py",
                 "--source-graph",graph,"--output","build/launcher-win"],"build-windows",
                env=env,cwd=source,timeout=420)
        finally:
            subprocess.run(["wineserver","-k"],env=env,timeout=12,check=False)
            subprocess.run(["wineserver","-w"],env=env,timeout=25,check=False)
        for platform,target in (("linux","launcher"),("windows","launcher-win")):
            first=q/"source"/"build"/target/"CoD-Coop-Launcher"
            expected={p.relative_to(first).as_posix():digest(p) for p in first.rglob("*") if p.is_file()}
            bundle=source/"build"/target/"CoD-Coop-Launcher"
            actual={p.relative_to(bundle).as_posix():digest(p) for p in bundle.rglob("*") if p.is_file()}
            changed=[name for name in sorted(actual.keys() | expected.keys()) if actual.get(name)!=expected.get(name)]
            exe="CoD-Coop-Launcher"+(".exe" if platform=="windows" else "")
            for name in changed:
                if name in (exe,"_internal/base_library.zip","launcher-build.json") and (bundle/name).is_file():
                    shutil.copy2(bundle/name,e/(platform+"-repeat-"+Path(name).name))
            compared[platform]={"bundled_files":len(actual),"pinned_files":len(expected),"changed":changed,
                                "expected_executable_sha256":expected[exe],"actual_executable_sha256":actual[exe],
                                "byte_identical":not changed}
except BaseException as error:
    report["error"]=repr(error)
    raise
finally:
    report["temporary_removed"]=scratch is not None and not scratch.exists()
    report["passed"]=report["temporary_removed"] and set(compared)=={"linux","windows"} and all(
        row["byte_identical"] for row in compared.values())
    (e/"result.json").write_text(json.dumps(report,indent=2)+"\n")
raise SystemExit(not report["passed"])
