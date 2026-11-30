"""Inspect exact staged PK3s, frozen installer member names and configuration names."""
from hashlib import sha256
import json
from pathlib import Path, PurePosixPath
import re
import sys
from zipfile import ZipFile

from PyInstaller.archive.readers import CArchiveReader

q=Path(__file__).resolve().parent
e=q/"evidence"
appdir=Path(sys.argv[1])
exe=appdir/"usr/bin/CoDCoop-Setup/CoDCoop-Setup"
package=json.loads((e/"integrated-package-result.json").read_text())
roots={"linux":appdir/"usr/bin/CoDCoop-Setup/suite","windows":q/"suite-windows"}
locks={platform:json.loads((e/f"runtime-lock-{platform}.json").read_text())["files"] for platform in roots}
checks=json.loads((e/"package-content.json").read_text())
assert checks["archive_runtime_inventories_exact"] and checks["exact_runtime_digests_verified"]
def digest(path):
    checksum = sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            checksum.update(block)
    return checksum.hexdigest()
assert package["candidate"] == checks["candidate"] == 31
assert checks["commit"] == package["commit"]
assert package["package_contents_verified"]
risky_name=re.compile(r"(?:^|/)(?:\.git|\.env(?:\.[^/]+)?|__pycache__|id_rsa|id_ed25519|"
                      r"session\.lock|runtime-state\.json|profile\.ini|userconfig\.cfg|uoconfig\.cfg)(?:/|$)"
                      r"|\.(?:pdb|dmp|qcow2|pem|pfx)$",re.I)
secret=re.compile(rb"(?im)^\s*(?:github_token|gh_token|steam_api_key|password|client_secret|"
                  rb"access_token|refresh_token|api_key)\s*[:=]\s*['\"]?[A-Za-z0-9+/=_-]{16,}"
                  rb"|-----BEGIN (?:[A-Z]+ )?PRIVATE KEY-----")
config_ext={".ini",".cfg",".conf",".json",".toml",".yaml",".yml",".env"}
findings=[]
stats={"locked_pk3_inventory":{},"pk3s_inspected":{},"frozen_member_records":{},"appdir_regular_entries":0,"configuration_count":0}
for platform,root in roots.items():
    pk3s={name:expected for name,expected in locks[platform].items() if name.lower().endswith(".pk3")}
    stats["locked_pk3_inventory"][platform]=len(pk3s)
    for name,expected in pk3s.items():
        assert digest(root/name)==expected,(platform,name)
        if expected in stats["pk3s_inspected"]:
            continue
        scanned=0
        with ZipFile(root/name) as z:
            for entry in z.infolist():
                if entry.is_dir():
                    continue
                member=entry.filename.replace("\\","/")
                normalized=PurePosixPath(member)
                if normalized.is_absolute() or ".." in normalized.parts or risky_name.search(member):
                    findings.append({"scope":"nested PK3 filename","archive":name,"member":member})
                if normalized.suffix.lower() in config_ext and entry.file_size<=524288:
                    stats["configuration_count"]+=1
                    if secret.search(z.read(entry)):
                        findings.append({"scope":"nested configuration indicator","archive":name,"member":member})
                scanned+=1
        stats["pk3s_inspected"][expected]={"path":name,"regular_members":scanned}
for label,binary in {"linux_setup":exe,
                     "linux_launcher":roots["linux"]/"coop/launcher/CoD-Coop-Launcher",
                     "windows_launcher":roots["windows"]/"coop/launcher/CoD-Coop-Launcher.exe"}.items():
    if label.endswith("launcher"):
        platform=label.split("_",1)[0]
        assert digest(binary)==locks[platform][f"coop/launcher/{binary.name}"]
    archive=CArchiveReader(str(binary))
    modules=set(archive.open_embedded_archive("PYZ.pyz").toc)
    names={name.replace("\\","/") for name in archive.toc}
    stats["frozen_member_records"][label]={"outer_entries":len(names),"modules":len(modules)}
    for name in sorted(names):
        if risky_name.search(name):
            findings.append({"scope":"frozen filename","bundle":label,"member":name})
        if PurePosixPath(name).suffix.lower() in config_ext:
            value=archive.extract(name)
            if len(value)<=524288:
                stats["configuration_count"]+=1
                if secret.search(value):
                    findings.append({"scope":"frozen configuration indicator","bundle":label,"member":name})
for path in appdir.rglob("*"):
    if path.is_file() and not path.is_symlink():
        stats["appdir_regular_entries"]+=1
        name=path.relative_to(appdir).as_posix()
        if risky_name.search(name):
            findings.append({"scope":"Linux AppDir filename","member":name})
        if path.suffix.lower() in config_ext and path.stat().st_size<=524288:
            stats["configuration_count"]+=1
            if secret.search(path.read_bytes()):
                findings.append({"scope":"Linux AppDir configuration indicator","member":name})
result={"package_commit":package["commit"],"sha256":{name:v["sha256"] for name,v in package["artifacts"].items()},
        "scope":"Candidate 31 locked PK3 member names and selected small text configuration files, frozen package table names and selected configurations, and staged Linux AppDir paths/configuration. No secret value is retained. Excludes executable bytecode and lower-level embedded contents.",
        "statistics":stats,"findings":findings,"redistribution_clearance":"unresolved"}
(e/"nested-package-content-audit.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({"unique_pk3":len(stats["pk3s_inspected"]),"configurations":stats["configuration_count"],
                  "findings":findings,"frozen_member_records":stats["frozen_member_records"]}))
