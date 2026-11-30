"""Check candidate 31 name conversion and lobby serialization in the QA VM."""
from hashlib import sha256
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
from secrets import token_hex
import sys
from threading import Thread

qa = Path(__file__).resolve().parent
evidence = qa / "evidence/native-name-check"
commit = json.loads((qa / "evidence/source-commit.json").read_text())["commit"]
executable = qa / "native-name-check.exe"
data = executable.read_bytes()
digest = sha256(data).hexdigest()
token = token_hex(12)
resource = f"/{token}/name-check.exe"
sys.path.insert(0, "/mnt/intern-1tb/.cod-work/winvm")
from winclient import ps


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != resource:
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *args):
        pass


with ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server:
    worker = Thread(target=server.serve_forever, daemon=True)
    worker.start()
    try:
        uri = f"http://10.0.2.2:{server.server_address[1]}{resource}"
        code, out, err = ps(rf"""
$ErrorActionPreference='Stop'
$qa='C:\CoopQA\release064-run4'
if ((Get-Content -LiteralPath "$qa\.codcoop-qa-owned" -Raw).Trim() -ne 'CoDCoop release064 run4') {{ throw 'Wrong QA root' }}
$test=Join-Path $qa 'native-name-check-run31'
if (Test-Path -LiteralPath $test) {{ throw 'Existing QA fixture' }}
New-Item -ItemType Directory -Path $test | Out-Null
Set-Content -LiteralPath "$test\.codcoop-qa-owned" 'CoDCoop candidate 31 QA name probe'
try {{
    $file=Join-Path $test 'name-check.exe'
    & curl.exe -fsS --max-time 60 -o $file '{uri}'
    if ($LASTEXITCODE -or (Get-FileHash -LiteralPath $file).Hash -ine '{digest}') {{ throw 'Probe checksum mismatch' }}
    $stdout=Join-Path $test 'stdout.txt'
    $stderr=Join-Path $test 'stderr.txt'
    $process=Start-Process -Wait -PassThru -FilePath $file -WindowStyle Hidden -RedirectStandardOutput $stdout -RedirectStandardError $stderr
    if ($process.ExitCode) {{ throw (Get-Content -Raw -LiteralPath $stderr) }}
    Get-Content -Raw -LiteralPath $stdout
}} finally {{
    if ((Get-Content -LiteralPath "$test\.codcoop-qa-owned" -Raw).Trim() -eq 'CoDCoop candidate 31 QA name probe') {{
        Remove-Item -LiteralPath $test -Recurse
    }}
}}
if (Test-Path -LiteralPath $test) {{ throw 'Temporary name fixture remains' }}
""")
        (evidence / "windows-run.log").write_text(out + err)
    finally:
        server.shutdown()
        worker.join(timeout=5)

assert code == 0
result = json.loads(out)
assert result["wire_roundtrip"] and result["duplicate_peer_slots"] == 2
result.update(candidate=31, commit=commit, probe_sha256=digest,
              platform="Windows 11 QEMU native Win32", temporary_removed=True,
              scope="Candidate Steam-name conversion and lobby helpers with synthetic inputs. The Steam client and game renderer are outside this check.")
(evidence / "result.json").write_text(json.dumps(result, indent=2) + "\n")
