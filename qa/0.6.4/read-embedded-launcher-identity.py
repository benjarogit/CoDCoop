"""Verify the release identity embedded in a frozen launcher without executing it."""
from dis import get_instructions
from hashlib import sha256
import json
from pathlib import Path
import sys

from PyInstaller.archive.readers import CArchiveReader

platform, executable, report = sys.argv[1:]
executable = Path(executable)
evidence = Path(report).parent
package = json.loads((evidence / "integrated-package-result.json").read_text())
lock = json.loads((evidence / f"runtime-lock-{platform}.json").read_text())
with executable.open("rb") as stream:
    checksum = sha256()
    for block in iter(lambda: stream.read(1024 * 1024), b""):
        checksum.update(block)
digest = checksum.hexdigest()
assert digest == lock["files"][f"coop/launcher/{executable.name}"]
assert digest == package["runtime"][platform]["launcher_sha256"]

reader = CArchiveReader(str(executable))
code = reader.open_embedded_archive("PYZ.pyz").extract("launcher_build_identity")
instructions = list(get_instructions(code))
keys = {"SOURCE_GRAPH_JSON", "LAUNCHER_VERSION", "LAUNCHER_BUILD"}
values = {
    current.argval: previous.argval
    for previous, current in zip(instructions, instructions[1:])
    if previous.opname == "LOAD_CONST" and current.opname == "STORE_NAME" and current.argval in keys
}
assert values.keys() == keys
graph = sha256(values["SOURCE_GRAPH_JSON"].encode("ascii")).hexdigest()
assert graph == package["launcher_graph"]
assert values["LAUNCHER_BUILD"] == graph[:8]
assert values["LAUNCHER_VERSION"] == lock["suite_version"] == "0.6.4"
identity = {"version": values["LAUNCHER_VERSION"], "build": values["LAUNCHER_BUILD"],
            "sha256": digest, "bytecode_python": sys.version.split()[0]}
Path(report).write_text(json.dumps(identity, indent=2) + "\n")
