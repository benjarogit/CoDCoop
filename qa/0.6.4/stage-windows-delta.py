from pathlib import Path
import hashlib
import json
import sys
sys.path.insert(0, '/mnt/intern-1tb/.cod-work/winvm')
from winclient import ps

root = Path(__file__).resolve().parent
evidence = root / 'evidence'
previous = root.with_name('qa-mainline064-run30')
delta = json.loads((evidence/'windows-repair-delta.json').read_bytes())
baseline_hash = hashlib.sha256((previous/'evidence/runtime-lock-windows.json').read_bytes()).hexdigest()
target_hash = hashlib.sha256((evidence/'runtime-lock-windows.json').read_bytes()).hexdigest()
command = rf"""
$ErrorActionPreference='Stop'
$qa='C:\CoopQA\release064-run4'
if((Get-Content -LiteralPath "$qa\.codcoop-qa-owned") -ne 'CoDCoop release064 run4'){{throw 'Unexpected QA root'}}
$old="$qa\package-mainline-run30"
$new="$qa\package-mainline-run31"
$zip="$qa\repair-delta-run31.zip"
if((Get-Content -LiteralPath "$old\.codcoop-qa-owned") -ne 'CoDCoop mainline064 Windows stage run30'){{throw 'Unexpected prior stage'}}
if((Get-FileHash -LiteralPath "$old\suite\coop\runtime-lock.json").Hash -ne '{baseline_hash}'){{throw 'Prior lock mismatch'}}
if((Test-Path -LiteralPath $new) -or (Test-Path -LiteralPath $zip)){{throw 'Target already exists'}}
if(Get-Process -Name CoDUOSP,CoDSP,Install-CoD-Coop -ErrorAction SilentlyContinue){{throw 'Game or installer in use'}}
if(Test-Path -LiteralPath "$qa\game\coop\session.lock"){{throw 'Game session lock exists'}}
$source=Join-Path $old 'suite'
if((Get-Item $old).Attributes -band 1024){{throw 'Old stage is a reparse point'}}
$items=@(Get-ChildItem -LiteralPath $source -Recurse -Force)
if($items | Where-Object {{ $_.Attributes -band 1024 }}){{throw 'Unexpected reparse point'}}
& curl.exe -fsS --retry 2 --max-time 60 -o $zip 'http://10.0.2.2:48180/native-repair-delta.zip'
if($LASTEXITCODE -or (Get-FileHash -LiteralPath $zip).Hash -ne '{delta["delta_sha256"]}'){{throw 'Delta transfer failed verification'}}
New-Item -ItemType Directory -Path "$new\suite" -Force | Out-Null
Set-Content -LiteralPath "$new\.codcoop-qa-owned" -Value 'CoDCoop mainline064 Windows stage run31'
$skip=@(tar.exe -tf $zip | Where-Object {{ $_.StartsWith('suite/') }} | ForEach-Object {{ $_.Substring(6).Replace('/','\') }})
if($LASTEXITCODE){{throw 'Delta inventory failed'}}
$linked=0
foreach($item in $items){{
    if($item.PSIsContainer){{continue}}
    $rel=$item.FullName.Substring($source.Length+1)
    if($skip -contains $rel){{continue}}
    $dest=Join-Path "$new\suite" $rel
    New-Item -ItemType Directory -Path (Split-Path $dest) -Force | Out-Null
    New-Item -ItemType HardLink -Path $dest -Target $item.FullName | Out-Null
    $linked++
}}
& tar.exe -xf $zip -C $new
if($LASTEXITCODE -ne 0){{throw 'Delta unpacking failed'}}
if((Get-FileHash -LiteralPath "$new\suite\coop\runtime-lock.json").Hash -ne '{target_hash}'){{throw 'New lock mismatch'}}
Remove-Item -LiteralPath $zip
[ordered]@{{hardlinked=$linked;deltaArchiveSha256='{delta["delta_sha256"]}';newLockSha256='{target_hash}'}} | ConvertTo-Json -Compress
"""
assert len(command.encode('utf-16le'))*4//3 < 7200
status, output, error = ps(command)
(evidence/'windows-repair-delta-stage.log').write_text(output + error)
if status:
    raise SystemExit(status)
report = json.loads(output)
assert report['hardlinked'] == (delta['baseline_locked_files'] + 1 - len(delta['changed_locked_files'])
                               - len(delta['changed_unlocked_files']))
(evidence/'windows-repair-delta-stage.json').write_text(json.dumps(report,indent=2)+'\n')
