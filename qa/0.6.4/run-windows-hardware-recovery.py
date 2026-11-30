from base64 import b64encode
from hashlib import sha256
import json
from pathlib import Path
import time
import sys

q=Path(__file__).resolve().parent
e=q/"evidence"
package=json.loads((e/"integrated-package-result.json").read_text())
assert package["candidate"] == 31 and package["package_contents_verified"]
runtime=package["runtime"]["windows"]
lock=runtime["runtime_lock_sha256"]
payload=(q/"windows-hardware-recovery.ps1").read_bytes().replace(b"EXPECTED_LOCK_SHA",lock.encode("ascii"))
boot = rb"""$ErrorActionPreference='Stop'
$log='C:\CoopQA\release064-run4\hardware-recovery-output-run31.txt'
try { & 'C:\CoopQA\release064-run4\hardware-recovery-run31-driver.ps1' | Set-Content -LiteralPath $log -Encoding UTF8 }
catch { $_ | Out-String | Set-Content -LiteralPath $log -Encoding UTF8; exit 1 }
"""
digest=sha256(payload).hexdigest()
boot_digest=sha256(boot).hexdigest()
sys.path.insert(0,"/mnt/intern-1tb/.cod-work/winvm")
from winclient import ps

guard=r"""
$ErrorActionPreference='Stop'
$ProgressPreference='SilentlyContinue'
$qa='C:\CoopQA\release064-run4'
if ((Get-Content -LiteralPath "$qa\.codcoop-qa-owned" -Raw).Trim() -ne 'CoDCoop release064 run4') {throw 'Unowned QA root'}
$file=Join-Path $qa 'hardware-recovery-run31-driver.ps1'
$boot=Join-Path $qa 'hardware-recovery-run31-driver-boot.ps1'
$log=Join-Path $qa 'hardware-recovery-output-run31.txt'
$task='CoDCoop-QA-HardwareRecovery31'
"""

def remote(body):
    status,out,err=ps(guard+body)
    if status:
        raise RuntimeError(out+err)
    return out.strip()

remote(r"""
if ((Test-Path -LiteralPath $file) -or (Test-Path -LiteralPath $boot) -or (Test-Path -LiteralPath $log) -or
    (Get-ScheduledTask -TaskName $task -ErrorAction SilentlyContinue)) { throw 'Existing desktop test' }
New-Item -ItemType File -Path $file,$boot | Out-Null
""")
for data, target in ((payload, "$file"), (boot, "$boot")):
    for index in range(0,len(data),900):
        chunk=b64encode(data[index:index+900]).decode()
        remote(rf"""
$chunk=[Convert]::FromBase64String('{chunk}')
$stream=[IO.File]::Open({target},[IO.FileMode]::Append)
try {{$stream.Write($chunk,0,$chunk.Length)}} finally {{$stream.Dispose()}}
""")
remote(rf"""
if ((Get-FileHash $file).Hash -ine '{digest}' -or (Get-FileHash $boot).Hash -ine '{boot_digest}') {{throw 'Script digest mismatch'}}
$tokens=$null
$errors=$null
$null=[Management.Automation.Language.Parser]::ParseFile($file,[ref]$tokens,[ref]$errors)
if ($errors.Count) {{throw ($errors | Out-String)}}
$action=New-ScheduledTaskAction -Execute 'powershell.exe' -Argument ('-NoProfile -NonInteractive -WindowStyle Hidden -ExecutionPolicy RemoteSigned -File "'+$boot+'"')
$principal=New-ScheduledTaskPrincipal -UserId "$env:COMPUTERNAME\coop" -LogonType Interactive -RunLevel Highest
Register-ScheduledTask -TaskName $task -Action $action -Principal $principal | Out-Null
Start-ScheduledTask -TaskName $task
""")
try:
    for _ in range(135):
        meta=json.loads(remote(r"""
$job=Get-ScheduledTask -TaskName $task
$info=Get-ScheduledTaskInfo -TaskName $task
@{state=$job.State.ToString();hasLog=(Test-Path -LiteralPath $log);result=$info.LastTaskResult} | ConvertTo-Json -Compress
"""))
        if meta["state"] not in ("Running","Queued") and meta["hasLog"]:
            break
        time.sleep(5)
    else:
        raise RuntimeError("Scheduled hardware recovery probe did not finish")
    content=remote("Get-Content -LiteralPath $log -Raw")
    (e/"windows-hardware-recovery.raw.log").write_text(content+"\n")
    if meta["result"]:
        raise RuntimeError("Windows hardware recovery failed, see saved output")
    result=json.loads(content)
finally:
    remote(rf"""
if ((Get-ScheduledTask -TaskName $task).State -in @('Running','Queued')) {{throw 'Probe still active'}}
if ((Get-FileHash $file).Hash -ine '{digest}' -or (Get-FileHash $boot).Hash -ine '{boot_digest}') {{throw 'Refused to remove changed scripts'}}
Unregister-ScheduledTask -TaskName $task -Confirm:$false
Remove-Item -LiteralPath $file,$boot
if (Test-Path -LiteralPath $log) {{Remove-Item -LiteralPath $log}}
""")
assert result["ok"] and result["temporaryRemoved"]
assert result["launcherSha256"] == runtime["launcher_sha256"]
assert result["hardwarePromptHandled"] and result["previousExitArchived"]
assert result["gameExit"]["code"]==0 and not result["gameExit"]["forced"]
result.update(candidate=31, commit=package["commit"],
              windows_zip_sha256=package["artifacts"]["Install-CoD-Coop-Windows-x86_64.zip"]["sha256"])
(e/"windows-hardware-recovery.json").write_text(json.dumps(result,indent=2)+"\n")
