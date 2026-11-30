"""Exercise packaged startup recovery with the original game files in a private fixture."""
import fcntl
from hashlib import file_digest
import json
import os
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory

q=Path(__file__).resolve().parent
repo=q.parents[1]
e=q/"evidence/startup-recovery-linux-run2"
e.mkdir()
source=Path("/mnt/daten/.codcoop-mainline064-guest-run2")
lease=repo/"run/qa-release064-run4/linux-game-fixture.lock"
modes=[("800x600","windowed",False)]
report={"candidate":31,"scope":"Candidate 31 Linux/Wine Pathfinder on private Xvfb with a synthetic previous exit and changed hardware values, using a freshly sealed copy of an installed fixture and an existing game profile with a config checksum.", "results":{}}
package=json.loads((q/"evidence/integrated-package-result.json").read_bytes())
report["commit"]=package["commit"]
report["appimage_sha256"]=package["artifacts"]["Install-CoD-Coop-Linux-x86_64.AppImage"]["sha256"]
def hashfile(path):
    with path.open("rb") as stream:
        return file_digest(stream,"sha256").hexdigest()
scratch=None
try:
    with lease.open("a") as lock, TemporaryDirectory(prefix=".codcoop-recovery-run31.",dir="/mnt/daten") as directory:
        fcntl.flock(lock,fcntl.LOCK_EX)
        assert (source/".codcoop-qa-owned").read_text().strip()=="CoDCoop mainline064 guest run2"
        pins=(q/"evidence/runtime-lock-linux.json").read_bytes()
        previous=(q.with_name("qa-mainline064-run28")/"evidence/runtime-lock-linux.json").read_bytes()
        assert previous==(source/"coop/runtime-lock.json").read_bytes()
        expected=json.loads(pins)["files"]
        old=json.loads(previous)["files"]
        assert old.keys()==expected.keys()
        changed={name for name in expected if expected[name]!=old[name]}
        assert changed=={"coop/launcher/CoD-Coop-Launcher","coop/launcher/_internal/base_library.zip",
                         "coop/launcher/launcher-build.json"}
        for name in ("codcoop_core.dll","ddraw.dll","plugins/yap/DDRAW.dll"):
            assert hashfile(source/name)==expected[name]
        scratch=Path(directory)
        game=scratch/"game"
        (game/"coop").mkdir(parents=True)
        (game/".codcoop-qa-owned").write_text("CoDCoop mainline064 uninstall run31")
        receipt=json.loads((source/"coop/install.json").read_bytes())
        files=set(receipt["files"]) | {"mss32.dll"} | {
            path.relative_to(source).as_posix() for path in (source/"miles").iterdir() if path.is_file()}
        for name in sorted((files | changed) - {"coop/install.json","coop/runtime-lock.json"}):
            original=q/"suite-linux"/name if name in changed else source/name
            assert original.is_file() and not original.is_symlink()
            dest=game/name
            dest.parent.mkdir(parents=True,exist_ok=True)
            if name in changed:
                assert hashfile(original)==expected[name]
                shutil.copy2(original,dest)
            else:
                os.link(original,dest)
        (game/"coop/runtime-lock.json").write_bytes(pins)
        if not (game/"coop/variants.json").is_file():
            shutil.copy2(source/"coop/variants.json",game/"coop/variants.json")
        profile=game/"sp_improved/uoconfig.cfg"
        assert not profile.exists()
        original_profile=source/"sp_improved/uoconfig.cfg"
        assert b'sys_configSum' in original_profile.read_bytes()
        shutil.copy2(original_profile,profile)
        launcher=game/"coop/launcher/CoD-Coop-Launcher"
        with (e/"seal.log").open("w") as io:
            subprocess.run([launcher,"--internal-command","suite","seal","--game",str(game),"--variant","sp_improved"],
                           cwd=game,stdout=io,stderr=io,check=True,timeout=180)
        assert json.loads((game/"coop/install.json").read_text())["runtime_lock_sha256"]==hashfile(game/"coop/runtime-lock.json")
        runner=scratch/"wine-log-runner"
        runner.write_text('#!/bin/sh\nWINEDEBUG=+loaddll exec wine "$@" +set logfile 2 +set com_maxfps 20\n')
        runner.chmod(0o700)
        env=dict(os.environ,WINEPREFIX=str(scratch/"prefix"),WINEDEBUG="-all",LIBGL_ALWAYS_SOFTWARE="1",
                 WINEDLLOVERRIDES="ddraw=n,b;mscoree=;mshtml=",LP_NUM_THREADS="1",MESA_EXTENSION_MAX_YEAR="2003",
                 CODCOOP_QA="1",CODCOOP_QA_NO_STEAM="1",QT_QPA_PLATFORM="offscreen")
        for name in ("DISPLAY","WAYLAND_DISPLAY","XAUTHORITY"):
            env.pop(name,None)
        for size,mode,restart in modes:
            label = size+("-restart" if restart else "")+("-"+mode if mode!="windowed" else "")
            dest=e/label
            dest.mkdir()
            case_env=dict(env,CODCOOP_QA_DISPLAY_MODE=mode,CODCOOP_DISPLAY_FOCUS="0",
                          CODCOOP_DISPLAY_STARTUP_RECOVERY="1",CODCOOP_DISPLAY_GAMEPLAY="0",
                          CODCOOP_QA_RUNNER=str(runner))
            try:
                with (dest/"driver.log").open("w") as out:
                    process=subprocess.run(["xvfb-run","-a","-s",f"-screen 0 {size}x24 -nolisten tcp",
                            "bash","-c",'wineboot -u || exit; exec "$@"',"display-qa","python3","-B",
                            str(q/"probe-installed-fullscreen.py"),str(game),str(dest),size,*(["restart"] if restart else [])],
                            env=case_env,cwd=scratch,stdout=out,stderr=out,timeout=460)
                result_path=dest/"result.json"
                report["results"][label]=json.loads(result_path.read_text()) if result_path.exists() else {"ok":False}
                report["results"][label]["driver_exit"]=process.returncode
            finally:
                subprocess.run(["wineserver","-k"],env=env,check=False,timeout=12)
                subprocess.run(["wineserver","-w"],env=env,check=False,timeout=20)
finally:
    report["temporary_removed"]=scratch is not None and not scratch.exists()
    report["passed"]=report["temporary_removed"] and len(report["results"])==len(modes) and all(row.get("ok") and row.get("previous_exit_archived") and row.get("hardware_prompt_handled") and row["driver_exit"]==0 for row in report["results"].values())
    (e/"result.json").write_text(json.dumps(report,indent=2)+"\n")
raise SystemExit(not report["passed"])
