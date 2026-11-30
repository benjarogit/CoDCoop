from base64 import b64encode
from hashlib import sha256
import json
from pathlib import Path
import sys
import time

root = Path(__file__).resolve().parent
evidence = root / 'evidence/windows-nameplate-runtime'
evidence.mkdir(exist_ok=True)
lock = sha256((root/'evidence/runtime-lock-windows.json').read_bytes()).hexdigest()
payload = (root/'windows-nameplates.ps1').read_bytes().replace(b'EXPECTED_LOCK_SHA',lock.encode())
digest = sha256(payload).hexdigest()
sys.path.insert(0, '/mnt/intern-1tb/.cod-work/winvm')
from winclient import ps

prefix = r"""
$ErrorActionPreference='Stop'
$qa='C:\CoopQA\release064-run4'
if ((Get-Content -LiteralPath "$qa\.codcoop-qa-owned") -ne 'CoDCoop release064 run4') { throw 'Wrong QA root' }
$path=Join-Path $qa 'windows-nameplates-run31.ps1'
$scratch=Join-Path $qa 'windows-nameplates-run31'
$task='CoDCoop-QA-WindowsNameplates31'
"""

def remote(body):
    status, out, error = ps(prefix + body)
    if status:
        raise RuntimeError(out + error)
    return out.strip()

remote(r"""
if ((Test-Path -LiteralPath $path) -or (Test-Path -LiteralPath $scratch) -or
    (Get-ScheduledTask -TaskName $task -ErrorAction SilentlyContinue)) { throw 'Existing pair fixture' }
New-Item -ItemType File -Path $path | Out-Null
""")
for offset in range(0, len(payload), 750):
    chunk = b64encode(payload[offset:offset+750]).decode('ascii')
    remote(rf"""
$stream=[IO.File]::Open($path,[IO.FileMode]::Append)
$bytes=[Convert]::FromBase64String('{chunk}')
try {{ $stream.Write($bytes,0,$bytes.Length) }} finally {{ $stream.Dispose() }}
""")
stage = remote(rf"""
if ((Get-FileHash -LiteralPath $path).Hash -ine '{digest}') {{ throw 'Driver hash mismatch' }}
$tokens=$null
$errors=$null
$null=[Management.Automation.Language.Parser]::ParseFile($path,[ref]$tokens,[ref]$errors)
if ($errors.Count) {{ throw ($errors | Out-String) }}
$action=New-ScheduledTaskAction -Execute 'powershell.exe' -Argument ('-NoProfile -ExecutionPolicy RemoteSigned -File "'+$path+'"')
$principal=New-ScheduledTaskPrincipal -UserId "$env:COMPUTERNAME\coop" -LogonType Interactive -RunLevel Highest
Register-ScheduledTask -TaskName $task -Action $action -Principal $principal | Out-Null
$previousRun=(Get-ScheduledTaskInfo -TaskName $task).LastRunTime.Ticks.ToString()
Start-ScheduledTask -TaskName $task
[ordered]@{{driverSha256='{digest}'; parserErrors=0; previousRun=$previousRun}} | ConvertTo-Json -Compress
""")
(evidence/'driver-stage.json').write_text(stage+'\n')
previous_run = int(json.loads(stage)['previousRun'])
deadline = time.monotonic() + 1550
while time.monotonic() < deadline:
    observation = json.loads(remote(rf"""
$result=Join-Path $scratch 'result.json'
$current=Get-ScheduledTask -TaskName $task
if ($current.State -in 'Running','Queued') {{
    [ordered]@{{state=$current.State.ToString()}} | ConvertTo-Json -Compress
}} else {{
    $info=Get-ScheduledTaskInfo -TaskName $task
    [ordered]@{{state=$current.State.ToString(); hasResult=(Test-Path -LiteralPath $result -PathType Leaf);
        lastTaskResult=$info.LastTaskResult; ran=($info.LastRunTime.Ticks -ne {previous_run}L)}} | ConvertTo-Json -Compress
}}
"""))
    if observation.get('hasResult'):
        result = remote(r"[IO.File]::ReadAllText((Join-Path $scratch 'result.json'))")
        break
    if observation.get('ran'):
        (evidence/'scheduler-terminal.json').write_text(json.dumps(observation, indent=2)+'\n')
        raise RuntimeError(f'Windows pair exited before writing its result: {observation}')
    time.sleep(5)
else:
    raise TimeoutError('Waiting for the Windows pair; task and test artifacts remain available')
(evidence/'result.json').write_text(result+'\n')
record = json.loads(result)
for name in ('host-events.jsonl','guest-events.jsonl','guest-first-events.jsonl','guest-first-stderr.log','host-stderr.log','guest-stderr.log','host-seal.log','guest-seal.log','host-seal.err','guest-seal.err'):
    out = remote(rf"if (Test-Path -LiteralPath (Join-Path $scratch '{name}')) {{ [IO.File]::ReadAllText((Join-Path $scratch '{name}')) }}")
    (evidence/name).write_text(out+'\n')
prior = root
expected = json.loads((prior/'evidence/runtime-lock-windows.json').read_bytes())['files']
assert record['candidate'] == 31 and len(record.get('runtime', {})) <= 6
assert all(value == expected[name] for name, value in record.get('runtime', {}).items())
if record['ok']:
    assert record['geometry']['occlusionObserved'] and record['geometry']['distanceObserved']
    assert all(record[phase]['code'] == 0 and not record[phase]['forced']
               for phase in ('firstGuestExit','guestExit','hostExit'))
    assert record['restored']['synchronizedNames'][0] == '4ae4676572'
package = json.loads((root/'evidence/integrated-package-result.json').read_bytes())
assert package['candidate'] == 31 and package['package_contents_verified']
record['runtime_package_candidate'] = 31
record['fixture'] = 'candidate 31 launcher and lock staged from archive-verified files, existing original game inputs, fresh receipt sealed by candidate launcher'
record['windows_archive_sha256'] = package['artifacts']['Install-CoD-Coop-Windows-x86_64.zip']['sha256']
remote(rf"""
if ((Get-Content -LiteralPath "$scratch\.codcoop-qa-owned") -ne 'CoDCoop candidate 31 Windows nameplates') {{ throw 'Wrong fixture' }}
if ((Get-FileHash -LiteralPath $path).Hash -ine '{digest}') {{ throw 'Driver changed' }}
if ((Get-ScheduledTask -TaskName $task).State -in 'Running','Queued') {{ throw 'Worker still active' }}
if ((Get-Item -LiteralPath $scratch).Attributes -band [IO.FileAttributes]::ReparsePoint) {{ throw 'Unsafe fixture directory' }}
if (Get-CimInstance Win32_Process | Where-Object {{ $_.ExecutablePath -like "$scratch\*" }}) {{ throw 'Fixture still has active processes' }}
Unregister-ScheduledTask -TaskName $task -Confirm:$false
Remove-Item -LiteralPath $scratch -Recurse -Force
Remove-Item -LiteralPath $path
if ((Test-Path -LiteralPath $scratch) -or (Test-Path -LiteralPath $path)) {{ throw 'Test files remain' }}
""")
record['temporary_removed'] = True
(evidence/'result.json').write_text(json.dumps(record, indent=2)+'\n')

raise SystemExit(not record['ok'])
