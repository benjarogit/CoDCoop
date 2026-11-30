from io import BytesIO
import json
import os
from pathlib import Path
import re
import subprocess
import tarfile
from tempfile import TemporaryDirectory

qa=Path(__file__).resolve().parent
e=qa/"evidence/exact-qa-followup-linux"
e.mkdir()
snapshot=json.loads((qa/"evidence/source-commit.json").read_text())
base=snapshot["package_base"]
commit=snapshot["commit"]
assert subprocess.check_output(["git","rev-parse","release/0.6.4-candidate31-build"],text=True).strip()==commit
cache=Path(subprocess.check_output(["uv","cache","dir"],text=True).strip())
with TemporaryDirectory(prefix="candidate31-qa-source.") as directory, TemporaryDirectory(prefix="candidate31-qa-venv.",dir=cache) as envdir:
    repo=Path(directory)
    paths=["tests","tools","installer","src","content","ui","campaign_patches","third_party","docs","site","build.sh","build.bat","LICENSE","README.md","README.de.md","AGENTS.md","CHANGELOG.md",".github"]
    data=subprocess.check_output(["git","archive",commit,*paths])
    with tarfile.open(fileobj=BytesIO(data)) as z:
        z.extractall(repo,filter="data")
    envpath=Path(envdir)
    exe=envpath/"bin/python"
    with (e/"dependencies.log").open("w") as log:
        subprocess.check_call(["uv","venv","--python","/usr/bin/python3.12",envdir],stdout=log,stderr=log)
        subprocess.check_call(["uv","pip","install","--offline","--link-mode","hardlink","--python",str(exe),
                               "-r",str(repo/"tools/requirements-launcher.txt"),"-r",str(repo/"site/requirements.txt")],
                              stdout=log,stderr=log)
    environment=dict(os.environ,QT_QPA_PLATFORM="offscreen",PYTHONDONTWRITEBYTECODE="1")
    versions=subprocess.check_output([str(exe),"-B","-c","import sys,PySide6,cryptography; print(sys.version.split()[0],PySide6.__version__,cryptography.__version__)"],env=environment,text=True).strip()
    with (e/"unittest.log").open("w") as log:
        completed=subprocess.run([str(exe),"-B","-m","unittest","discover","-s","tests","-v"],
                                 cwd=repo,env=environment,stdout=log,stderr=log,timeout=420)
assert not repo.exists() and not envpath.exists()
log=(e/"unittest.log").read_text(errors="replace")
summary=re.search(r"(?m)^Ran \d+ tests? in .+$",log)
outcome=re.search(r"(?m)^(OK|FAILED)(?: \([^\n]+\))?$",log)
result={"package_commit":base,"commit":commit,"versions":versions,"summary":summary[0] if summary else None,
        "outcome":outcome[0] if outcome else None,"exit_code":completed.returncode,
        "temporary_removed":True,"passed":completed.returncode==0 and outcome is not None and outcome[1]=="OK"}
(e/"result.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result))
raise SystemExit(not result["passed"])
