"""Run the exact candidate Python source suite inside the existing Windows QA VM."""
import base64
from hashlib import sha256
from io import BytesIO
from zipfile import ZipFile, ZIP_DEFLATED
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import re
from secrets import token_hex
import subprocess
import sys
from threading import Thread

sys.path.insert(0,"/mnt/intern-1tb/.cod-work/winvm")
from winclient import ps

q=Path(__file__).resolve().parent
e=q/"evidence/windows-source-qa312-run2"
e.mkdir()
commit=subprocess.check_output(["git","rev-parse","release/0.6.4-candidate31-build"],text=True).strip()
paths=[".github","AGENTS.md","README.md","README.de.md","LICENSE","CHANGELOG.md","build.bat","build.sh",
       "campaign_patches","content","docs","installer","site","src","tests","third_party","tools","ui"]
sources=subprocess.check_output(["git","archive","--format=zip",commit,*paths])
runtime=q.parents[1]/"run/windows-python-dev6"
library=runtime/"Lib/site-packages"
runtime_files={f.name:f for f in runtime.iterdir()
               if f.is_file() and f.suffix.lower() in {".dll",".exe",".zip",".pyd"} and f.name!="pythonw.exe"}
cffi=library/"_cffi_backend.cp312-win_amd64.pyd"
runtime_files[cffi.name]=cffi
assert {"python312.dll","python312.zip","python.exe",cffi.name} <= runtime_files.keys()
buffer=BytesIO()
private_pth="""python312.zip
.
C:\\CoopQA\\gui-source-run4\\qt
C:\\CoopQA\\gui-source-run4\\deps
../source/tools
../source/tests
import site
"""
with ZipFile(buffer,"w",ZIP_DEFLATED,compresslevel=5) as updated:
    updated.writestr("candidate-source.zip",sources)
    for name,file in runtime_files.items():
        updated.write(file,"python/"+name)
    updated.writestr("python/python312._pth",private_pth)
archive=buffer.getvalue()
digest=sha256(archive).hexdigest()
secret=token_hex(12)

class ArchiveHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != f"/{secret}/candidate31.zip":
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header("Content-Type","application/zip")
        self.send_header("Content-Length",str(len(archive)))
        self.end_headers()
        self.wfile.write(archive)

    def log_message(self,*args):
        pass

preamble=r"""
$ErrorActionPreference='Stop'
$ProgressPreference='SilentlyContinue'
$qa='C:\CoopQA\release064-run4'
if ((Get-Content -LiteralPath "$qa\.codcoop-qa-owned" -Raw).Trim() -ne 'CoDCoop release064 run4') {
    throw 'QA parent marker mismatch'
}
$work=Join-Path $qa 'windows-source312-run4'
$marker='CoDCoop candidate 31 isolated native Python 3.12 QA'
"""
report={"commit":commit,"source_archive_sha256":digest,"selected_git_paths":paths,"runtime_file_count":len(runtime_files),"git_source_zip_sha256":sha256(sources).hexdigest(),
        "scope":"Exact candidate 31 Git source, isolated Windows 11 QEMU Python 3.12 runtime with pinned QA dependencies. Hosted CI and native probe binaries are separate."}
driver = """import subprocess
import sys
from pathlib import Path

stdout, stderr, status = map(Path, sys.argv[1:])
with stdout.open('wb') as out, stderr.open('wb') as err:
    completed = subprocess.run([sys.executable, '-X', 'utf8', '-B', '-m', 'unittest',
                                'discover', '-s', 'tests', '-v'],
                               stdout=out, stderr=err, timeout=720)
status.write_text(str(completed.returncode), encoding='ascii')
raise SystemExit(completed.returncode)
"""
encoded=base64.b64encode(driver.encode()).decode("ascii")

with ThreadingHTTPServer(("127.0.0.1",0),ArchiveHandler) as server:
    worker=Thread(target=server.serve_forever,daemon=True)
    worker.start()
    try:
        endpoint=f"http://10.0.2.2:{server.server_address[1]}/{secret}/candidate31.zip"
        script=preamble+r"""
if (Test-Path -LiteralPath $work) { throw 'Choose a fresh QA work directory' }
New-Item -Path $work -ItemType Directory | Out-Null
Set-Content -LiteralPath "$work\.codcoop-qa-owned" -Value $marker -Encoding ASCII
Invoke-WebRequest -UseBasicParsing -Uri 'ENDPOINT' -OutFile "$work\candidate31.zip" -TimeoutSec 90
if ((Get-FileHash "$work\candidate31.zip" -Algorithm SHA256).Hash -ne 'DIGEST') { throw 'Archive hash mismatch' }
Expand-Archive -LiteralPath "$work\candidate31.zip" -DestinationPath $work
Expand-Archive -LiteralPath "$work\candidate-source.zip" -DestinationPath "$work\source"
$python="$work\python\python.exe"
New-Item -Path "$work\temp" -ItemType Directory | Out-Null
$env:TEMP="$work\temp"
$env:TMP="$work\temp"
$env:QT_QPA_PLATFORM='offscreen'
$version=& $python -B -c 'import sys,PySide6,cryptography,_cffi_backend; print(sys.version.split()[0], PySide6.__version__, cryptography.__version__, _cffi_backend.__version__)'
Set-Content -LiteralPath "$work\runtime.txt" -Value $version -Encoding ASCII
Push-Location "$work\source"
try {
    [IO.File]::WriteAllBytes("$work\driver.py",[Convert]::FromBase64String('DRIVER'))
    & $python -X utf8 -B "$work\driver.py" "$work\stdout.log" "$work\unittest.log" "$work\exit.txt"
    $testExit=$LASTEXITCODE
} finally { Pop-Location }
[pscustomobject]@{Python=$version; ExitCode=$testExit; ExactArchive=$true} | ConvertTo-Json -Compress
""".replace("ENDPOINT",endpoint).replace("DIGEST",digest).replace("DRIVER",encoded)
        code,out,err=ps(script)
        (e/"remote-invocation.log").write_text(out+err)
    finally:
        server.shutdown()
        worker.join(timeout=5)
if code!=0:
    raise SystemExit("Windows QA invocation failed. See remote-invocation.log.")
meta=json.loads(out)
assert meta["Python"].split() == ["3.12.10","6.12.0","50.0.2","2.1.1"],meta
report.update(meta)
for name in ("unittest.log","stdout.log"):
    code,out,err=ps(preamble+r"""
if ((Get-Content -LiteralPath "$work\.codcoop-qa-owned" -Raw).Trim() -ne $marker) { throw 'QA marker mismatch' }
[Console]::Write([Convert]::ToBase64String([IO.File]::ReadAllBytes("$work\LOGNAME")))
""".replace("LOGNAME",name))
    if code!=0:
        raise SystemExit("Could not collect "+name)
    import base64
    data=base64.b64decode(out.strip(),validate=True)
    (e/name).write_bytes(data)
code,out,err=ps(preamble+r"""
if ((Get-Content -LiteralPath "$work\.codcoop-qa-owned" -Raw).Trim() -ne $marker) { throw 'QA marker mismatch' }
if (-not (Test-Path -LiteralPath "$work\exit.txt")) { throw 'QA results missing' }
if ((Get-Item -LiteralPath $work).Attributes -band [IO.FileAttributes]::ReparsePoint) { throw 'QA root is a reparse point' }
Remove-Item -LiteralPath $work -Recurse -Force
Write-Output (-not (Test-Path -LiteralPath $work))
""")
report["temporary_removed"]=code==0 and out.strip()=="True"
log=(e/"unittest.log").read_text(encoding="utf-8",errors="replace")
match=re.search(r"Ran (\d+) tests? in",log)
report["test_count"]=int(match[1]) if match else None
skips=re.search(r"skipped=(\d+)",log)
report["skipped"]=int(skips[1]) if skips else 0
report["passed"]=meta["ExitCode"]==0 and match is not None and report["temporary_removed"]
(e/"result.json").write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps({k:report[k] for k in ("Python","ExitCode","test_count","skipped","temporary_removed","passed")}))
raise SystemExit(not report["passed"])
