#!/usr/bin/env python3
"""Pinned CoDCoop suite validation and launch preparation (standard library only).

No game state is trusted from the network. A receipt describes one complete
installation; gameplay fingerprints omit approved localization and personal settings.
"""
import argparse
from runtime_protocol import core_protocol, required_feature_mask, require_core_features
import configparser
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path, PurePosixPath, PureWindowsPath
import re
import shlex
import stat
import subprocess
import sys
import tempfile
from frozen_runtime import external_environment, spawn_owned

HEX = re.compile(r"[0-9a-f]{64}\Z")
PROTOCOL = 9
RUNTIME = ("ddraw.dll", "codcoop_core.dll", "steam_api.dll", "plugins/yap/DDRAW.dll")


class VerificationCancelled(Exception):
    """The session owner cancelled its installation check."""


def check_cancelled(cancelled):
    if cancelled is not None and cancelled():
        raise VerificationCancelled()


def sha256(path, *, cancelled=None):
    h = hashlib.sha256()
    with open(path, "rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            check_cancelled(cancelled)
            h.update(block)
    return h.hexdigest()


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("ascii")


def atomic_write(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, name = tempfile.mkstemp(prefix=".coop-", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(name, path)
    finally:
        if os.path.exists(name):
            os.unlink(name)


def resolve(root, relative):
    """Resolve known package names on Main/main filesystems without traversal."""
    root = Path(root).resolve()
    name = PurePosixPath(relative)
    if not relative or name.is_absolute() or ".." in name.parts or "\\" in relative or ":" in relative:
        raise ValueError("unsafe package path: " + relative)
    path = root
    for part in name.parts:
        exact = path / part
        if path.is_dir():
            matches = [p for p in path.iterdir() if p.name.lower() == part.lower()]
            if len(matches) > 1:
                raise ValueError("ambiguous path: " + relative)
            path = matches[0] if matches else exact
        else:
            path = exact
    if not path.resolve().is_relative_to(root):
        raise ValueError("package symlink escapes installation: " + relative)
    return path


def approved_localizations(manifest):
    """Only reviewed path/hash pairs may differ without changing gameplay."""
    catalog = manifest.get("approved_localizations", {})
    if not isinstance(catalog, dict):
        raise ValueError("invalid approved localization catalog")
    result = {}
    for name, hashes in catalog.items():
        if (not re.fullmatch(r"(?:Main|uo)/localized_[A-Za-z0-9_]+\.pk3", name, re.I | re.ASCII)
                or name.lower() in result or not isinstance(hashes, list) or not hashes
                or any(not isinstance(value, str) or not HEX.fullmatch(value) for value in hashes)):
            raise ValueError("invalid approved localization entry: " + name)
        result[name.lower()] = frozenset(hashes)
    return result


def load_manifest(game, manifest=None):
    path = Path(manifest) if manifest else Path(game) / "coop/variants.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("schema") != 1 or data.get("protocol") != PROTOCOL or not data.get("complete_suite_required"):
        raise ValueError("unsupported suite manifest")
    ids = [v["id"] for v in data["variants"]]
    if ids != ["cod1", "uo", "sp_improved", "united_fronts"]:
        raise ValueError("incomplete/unknown campaign set")
    for variant in data["variants"]:
        if not re.fullmatch(r"[a-z_0-9]+", variant["id"]):
            raise ValueError("unsafe variant id")
        if not re.fullmatch(r"[A-Za-z_0-9]*", variant["fs_game"]):
            raise ValueError("unsafe fs_game")
        if variant.get("save_root", native_save_root(variant)) != native_save_root(variant):
            raise ValueError("campaign save area does not match its native profile")
    approved_localizations(data)
    required_feature_mask(data)
    return data, sha256(path)


def native_save_root(variant):
    return (variant["fs_game"] or ("Main" if variant["id"] == "cod1" else "uo")) + "/save"


def local_save_summary(game, manifest):
    """Read actual local save metadata; never infer mission completion from it."""
    result = {}
    for variant in manifest["variants"]:
        entry = {"count": 0, "latest": None}
        try:
            folder = resolve(game, native_save_root(variant))
            saves = []
            if folder.is_symlink():
                raise ValueError("save area is a symlink")
            if folder.is_dir():
                reparse = getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0x400)
                if getattr(folder.stat(follow_symlinks=False), "st_file_attributes", 0) & reparse:
                    raise ValueError("save area is a reparse point")
                base = folder.resolve()
                def real_node(path):
                    metadata = path.stat(follow_symlinks=False)
                    return (not path.is_symlink() and
                            not getattr(metadata, "st_file_attributes", 0) & reparse and
                            path.resolve().is_relative_to(base))
                def inaccessible(_error):
                    entry["unavailable"] = True
                for current, directories, filenames in os.walk(folder, followlinks=False, onerror=inaccessible):
                    parent = Path(current)
                    directories[:] = [name for name in directories if real_node(parent / name)]
                    for name in filenames:
                        path = parent / name
                        try:
                            if path.suffix.lower() == ".svg" and real_node(path) and path.is_file():
                                saves.append((path.stat().st_mtime, path.relative_to(folder).as_posix()))
                        except OSError:
                            entry["unavailable"] = True
            entry["count"] = len(saves)
            if saves:
                modified, name = max(saves)
                entry["latest"] = {"name": name, "modified": datetime.fromtimestamp(modified, timezone.utc).isoformat()}
        except (OSError, ValueError, OverflowError):
            entry["unavailable"] = True
        result[variant["id"]] = entry
    return result


def read_lock(game, manifest, manifest_hash):
    path = resolve(game, "coop/runtime-lock.json")
    lock = json.loads(path.read_text(encoding="utf-8"))
    if lock.get("suite_version") != manifest["suite_version"] or lock.get("manifest_sha256") != manifest_hash:
        raise ValueError("runtime lock does not match suite manifest")
    files = lock.get("files", {})
    if not all(key in files for key in RUNTIME):
        raise ValueError("runtime lock is missing required Coop/YAP modules")
    if not files or not all(isinstance(v, str) and HEX.fullmatch(v) for v in files.values()):
        raise ValueError("invalid runtime lock hashes")
    return lock


def localization_inventory(game):
    path = resolve(game, "coop/languages/en/manifest.json")
    if not path.is_file():
        return {}
    inventory = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(inventory, dict) or inventory.get("schema") != 1 or inventory.get("language") != "en":
        raise ValueError("invalid canonical English inventory")
    files = inventory.get("files")
    if not isinstance(files, dict) or not files:
        raise ValueError("empty canonical English inventory")
    for name, info in files.items():
        if not re.fullmatch(r"(?:Main|uo)/localized_english_[A-Za-z0-9_]+\.pk3", name):
            raise ValueError("unsafe canonical English path: " + name)
        if not isinstance(info, dict) or not isinstance(info.get("sha256"), str) or not HEX.fullmatch(info["sha256"]):
            raise ValueError("invalid canonical English hash: " + name)
    return files


def content_files(game, manifest):
    """All effective content, including additional PK3s, is accounted for."""
    names = {item["path"].lower(): item["path"] for item in manifest["required"]}
    for variant in manifest["variants"]:
        for folder in variant["content_roots"]:
            base = resolve(game, folder)
            if base.is_dir():
                for path in base.rglob("*"):
                    if path.is_file() and (path.suffix.lower() == ".pk3" or (path.suffix.lower() == ".json" and "eweapons" in [x.lower() for x in path.parts])) and "localized_backup" not in path.parts:
                        relative = folder + "/" + path.relative_to(base).as_posix()
                        names.setdefault(relative.lower(), relative)
    # YAP loads this optional global definition layer before uo/mod layers.
    # It lives outside the engine's normal content roots but changes weapons.
    global_weapons = resolve(game, "eWeapons")
    if global_weapons.is_dir():
        for path in global_weapons.rglob("*"):
            if path.is_file() and path.suffix.lower() == ".json":
                relative = "eWeapons/" + path.relative_to(global_weapons).as_posix()
                names.setdefault(relative.lower(), relative)
    english = localization_inventory(game)
    if english:
        names["coop/languages/en/manifest.json"] = "coop/languages/en/manifest.json"
        for name in english:
            relative = "coop/languages/en/" + name
            names[relative.lower()] = relative
    return set(names.values())


def fingerprints(game, manifest, files):
    localized = approved_localizations(manifest)
    result = {}
    for variant in manifest["variants"]:
        roots = {r.lower() for r in variant["content_roots"]}
        entries = []
        for name, digest in files.items():
            parts = PurePosixPath(name)
            lower = name.lower()
            included = (lower in {variant["exe"].lower(), "ddraw.dll", "codcoop_core.dll"}
                        or (parts.parts[0].lower() in roots and lower.endswith(".pk3")
                            and digest not in localized.get(lower, ()))
                        or (parts.parts[0].lower() in roots and "/eweapons/" in lower and lower.endswith(".json"))
                        or (variant["yap"] and lower.startswith("eweapons/") and lower.endswith(".json"))
                        or (variant["yap"] and (lower.startswith("plugins/yap/") or lower.startswith("menuwide/") or lower.startswith("yap_raw/"))))
            engine_dlls = ("uo_gamex86.dll", "uo_cgamex86.dll", "uo_uix86.dll") if variant["engine"] == "uo" else ("gamex86.dll", "cgamex86.dll", "uix86.dll")
            if included or lower in engine_dlls:
                entries.append([lower, digest])
        result[variant["id"]] = hashlib.sha256(canonical(sorted(entries))).hexdigest()
    return result


def installed_content_names(game, manifest, lock):
    inventory_path = "coop/languages/en/manifest.json"
    if resolve(game, inventory_path).is_file() and inventory_path not in {name.lower() for name in lock["files"]}:
        raise ValueError("unowned canonical English inventory; repair with a complete suite payload")
    names_by_case = {n.lower(): n for n in content_files(game, manifest)}
    names_by_case.update({n.lower(): n for n in lock["files"]})
    names_by_case.update({item["path"].lower(): item["path"] for item in manifest["required"]})
    return sorted(names_by_case.values())


def collect(game, manifest, manifest_hash, *, names=None, lock=None, cancelled=None):
    if core_protocol(resolve(game, "codcoop_core.dll")) != PROTOCOL:
        raise ValueError("Core protocol does not match manifest/checker protocol")
    require_core_features(resolve(game, "codcoop_core.dll"), required_feature_mask(manifest))
    game = Path(game).resolve()
    if lock is None:
        lock = read_lock(game, manifest, manifest_hash)
    if names is None:
        names = installed_content_names(game, manifest, lock)
    files = {}
    for name in names:
        check_cancelled(cancelled)
        path = resolve(game, name)
        if not path.is_file():
            raise ValueError("missing required file: " + name)
        files[name] = sha256(path, cancelled=cancelled)
    for item in manifest["required"]:
        expected = item.get("sha256")
        allowed = item.get("sha256_any", [expected] if expected else [])
        if allowed and files[item["path"]] not in allowed:
            raise ValueError("wrong pinned content: " + item["path"])
    for name, expected in lock["files"].items():
        if files[name] != expected:
            raise ValueError("wrong runtime module: " + name)
    for name, info in localization_inventory(game).items():
        if files["coop/languages/en/" + name] != info["sha256"]:
            raise ValueError("wrong canonical English backup: " + name)
    return files


if os.name == "nt":
    import ctypes
    from ctypes import wintypes
    import msvcrt

    class FileBasicInfo(ctypes.Structure):
        _fields_ = [(name, ctypes.c_int64) for name in
                    ("creation", "access", "write", "change")] + [("attributes", wintypes.DWORD)]

    class FileIdInfo(ctypes.Structure):
        _fields_ = [("volume_serial", ctypes.c_uint64), ("file_id", ctypes.c_ubyte * 16)]

    file_info = ctypes.WinDLL("kernel32", use_last_error=True).GetFileInformationByHandleEx
    file_info.argtypes = (wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p, wintypes.DWORD)
    file_info.restype = wintypes.BOOL


def installation_snapshot(game, names, *, cancelled=None):
    """Collect change stamps without reading the contents of the game files."""
    stamps = {}
    try:
        for name in names:
            check_cancelled(cancelled)
            path = resolve(game, name)
            if os.name == "nt":
                with path.open("rb") as stream:
                    handle = msvcrt.get_osfhandle(stream.fileno())
                    basic = FileBasicInfo()
                    identity = FileIdInfo()
                    if (not file_info(handle, 0, ctypes.byref(basic), ctypes.sizeof(basic))
                            or not file_info(handle, 18, ctypes.byref(identity), ctypes.sizeof(identity))):
                        return None
                    metadata = os.fstat(stream.fileno())
                    device = identity.volume_serial
                    file_id = int.from_bytes(bytes(identity.file_id), 'little')
                    modified, changed = basic.write, basic.change
            else:
                metadata = path.stat()
                device, file_id = metadata.st_dev, metadata.st_ino
                modified, changed = metadata.st_mtime_ns, metadata.st_ctime_ns
            if not changed or not file_id or not stat.S_ISREG(metadata.st_mode):
                return None
            stamps[name] = [device, file_id, metadata.st_size, modified, changed]
    except (OSError, ValueError):
        return None
    return stamps


def save_verification(game, manifest, lock, receipt_path, names, before, receipt_hash, *, cancelled=None):
    if before is None:
        return False
    try:
        if (installed_content_names(game, manifest, lock) != names
                or installation_snapshot(game, names, cancelled=cancelled) != before
                or sha256(receipt_path) != receipt_hash):
            return False
        atomic_write(Path(game) / "coop/verification-cache.json", canonical({
            "schema": 1, "root": str(Path(game).resolve()), "receipt": receipt_hash, "files": before,
        }))
        return True
    except (OSError, ValueError):
        return False


def seal_installation(game):
    manifest, manifest_hash = load_manifest(game)
    lock = read_lock(game, manifest, manifest_hash)
    names = installed_content_names(game, manifest, lock)
    before = installation_snapshot(game, names)
    files = collect(game, manifest, manifest_hash, names=names, lock=lock)
    receipt = {"schema": 1, "suite_version": manifest["suite_version"],
               "manifest_sha256": manifest_hash,
               "runtime_lock_sha256": sha256(resolve(game, "coop/runtime-lock.json")),
               "files": files, "variants": fingerprints(game, manifest, files)}
    receipt_path = Path(game) / "coop/install.json"
    data = canonical(receipt) + b"\n"
    atomic_write(receipt_path, data)
    save_verification(game, manifest, lock, receipt_path, names, before, hashlib.sha256(data).hexdigest())
    return receipt


def check_installation(game, *, quick=False, cancelled=None):
    errors = []
    try:
        check_cancelled(cancelled)
        manifest, manifest_hash = load_manifest(game)
        receipt_path = resolve(game, "coop/install.json")
        receipt_data = receipt_path.read_bytes()
        receipt = json.loads(receipt_data)
        if receipt.get("schema") != 1 or receipt.get("suite_version") != manifest["suite_version"] or receipt.get("manifest_sha256") != manifest_hash:
            raise ValueError("installation receipt belongs to a different suite")
        if receipt.get("runtime_lock_sha256") != sha256(resolve(game, "coop/runtime-lock.json")):
            raise ValueError("runtime lock changed since installation")
        lock = read_lock(game, manifest, manifest_hash)
        names = installed_content_names(game, manifest, lock)
        before = installation_snapshot(game, names, cancelled=cancelled)
        receipt_hash = hashlib.sha256(receipt_data).hexdigest()
        cached = False
        refreshed = False
        previous = None
        if quick and before is not None:
            try:
                cache = json.loads(resolve(game, "coop/verification-cache.json").read_bytes())
                expected = receipt.get("files")
                if (isinstance(cache, dict) and cache.get("schema") == 1
                        and cache.get("root") == str(Path(game).resolve()) and cache.get("receipt") == receipt_hash
                        and isinstance(expected, dict) and expected.keys() == before.keys()):
                    stamps = cache.get("files")
                    if (isinstance(stamps, dict) and stamps.keys() == before.keys()
                            and all(isinstance(stamp, list) and len(stamp) == 5
                                    and all(type(value) is int for value in stamp) for stamp in stamps.values())):
                        previous = stamps
            except (OSError, ValueError):
                pass
        if previous is not None:
            cached = previous == before
            if not cached:
                for name in names:
                    check_cancelled(cancelled)
                    if previous[name] != before[name] and sha256(resolve(game, name), cancelled=cancelled) != expected[name]:
                        raise ValueError("content changed since installation: " + name)
                # A new file set, receipt or stamp change during this pass
                # invalidates the cached results. Read all content in that case.
                refreshed = save_verification(game, manifest, lock, receipt_path, names, before, receipt_hash,
                                              cancelled=cancelled)
                if not refreshed:
                    if sha256(receipt_path) != receipt_hash:
                        raise ValueError("installation receipt changed during verification; check again")
                    names = installed_content_names(game, manifest, lock)
                    before = installation_snapshot(game, names, cancelled=cancelled)
        if not cached and not refreshed:
            files = collect(game, manifest, manifest_hash, names=names, lock=lock, cancelled=cancelled)
            if files != receipt.get("files"):
                changed = sorted(k for k in files.keys() | receipt.get("files", {}).keys() if files.get(k) != receipt.get("files", {}).get(k))
                raise ValueError("content changed since installation: " + ", ".join(changed[:12]))
            if fingerprints(game, manifest, files) != receipt.get("variants"):
                raise ValueError("campaign fingerprints do not match receipt")
            save_verification(game, manifest, lock, receipt_path, names, before, receipt_hash,
                              cancelled=cancelled)
        check_cancelled(cancelled)
        return {"ok": True, "errors": [], "suite_version": manifest["suite_version"], "variants": receipt["variants"],
                "local_saves": local_save_summary(game, manifest), "reused_verification": cached}
    except (OSError, ValueError, KeyError, TypeError) as error:
        errors.append(str(error))
    return {"ok": False, "errors": errors}


def _write_profile(game, variant_id, manifest, digests, core_hash, loader_hash):
    variant = next((v for v in manifest["variants"] if v["id"] == variant_id), None)
    if not variant:
        raise ValueError("unknown campaign variant")
    profile = ("[coop]\nprotocol={protocol}\nvariant={id}\nengine={engine}\ndigest={digest}\ncore_sha256={core}\nloader_sha256={loader}\n".format(
        **variant, protocol=PROTOCOL, digest=digests[variant_id], core=core_hash, loader=loader_hash))
    atomic_write(game / "coop/profile.ini", profile.encode("ascii"))
    return variant


def prepare(game, variant_id, *, quick=False, cancelled=None):
    game = Path(game).resolve()
    result = check_installation(game, quick=quick, cancelled=cancelled)
    if not result["ok"]:
        raise ValueError("; ".join(result["errors"]))
    manifest, _ = load_manifest(game)
    return _write_profile(game, variant_id, manifest, result["variants"],
                          sha256(game / "codcoop_core.dll"), sha256(game / "ddraw.dll"))


def seal_and_prepare(game, variant_id):
    """Seal and prepare the installed profile with one complete hash pass."""
    game = Path(game).resolve()
    receipt = seal_installation(game)
    manifest, manifest_hash = load_manifest(game)
    if receipt["manifest_sha256"] != manifest_hash:
        raise ValueError("suite manifest changed while preparing installation")
    return _write_profile(game, variant_id, manifest, receipt["variants"],
                          receipt["files"]["codcoop_core.dll"], receipt["files"]["ddraw.dll"])


def normalize_join_address(address):
    address = address.strip()
    match = re.fullmatch(r'(?:steam:([0-9]{17})|https://(?:www\.)?steamcommunity\.com/profiles/([0-9]{17})/?|([0-9]{17}))', address, re.IGNORECASE)
    if match:
        steam_id = next(value for value in match.groups() if value is not None)
        account = int(steam_id)
        if 76561197960265728 < account <= 76561197960265728 + 0xffffffff:
            return 'steam:' + steam_id
    if re.fullmatch(r'(?:[0-9]{1,3}\.){3}[0-9]{1,3}(?::[0-9]+)?|steam:[0-9]+', address):
        return address
    raise ValueError("invalid host address")


def launch_arguments(game, variant_id, runner=None, host=None, map_name=None, hosting=False,
                     port=28960, difficulty=1, expected_players=1, *, windowed=False, cancelled=None):
    game = Path(game).resolve()
    variant = prepare(game, variant_id, quick=True, cancelled=cancelled)
    args = [] if os.name == "nt" else shlex.split(runner or "wine")
    args += [str(resolve(game, variant["exe"])), "+set", "fs_basepath", str(game), "+set", "fs_homepath", str(game), "+set", "fs_cdpath", str(game), "+set", "fs_game", variant["fs_game"], "+set", "com_introplayed", "1", "+set", "coop_mainline", "1" if variant_id == "sp_improved" else "0"]
    args += ["+set", "coop_mainline_handoff", "1" if hosting and variant_id == "sp_improved" else "0",
             "+set", "coop_mainline_finished", "0"]
    if variant_id == "united_fronts":
        # Late joins preload the host's verified resources before the map loads.
        # Large United Fronts maps can exceed the engine's default memory pool.
        args += ["+set", "com_hunkmegs", "512"]
    if windows_software_gl(game):
        # The legacy automatic mode selector can fail to find a mode on a
        # software-only Windows display, even if the driver loaded correctly.
        requested, fitted = windows_software_resolution(game, variant)
        width, height = fitted
        # The engine archives the effective mode. Keep the requested size
        # alongside it, and only reuse it while the effective mode still matches.
        saved_size = ("%dx%d:%dx%d" % (*requested, *fitted)) if requested != fitted else "0"
        args += ["+set", "r_fullscreen", "0", "+set", "r_mode_auto", "0",
                 "+set", "r_mode", "-1", "+set", "r_customwidth", str(width),
                 "+set", "r_customheight", str(height), "+seta", "coop_mesa_resolution", saved_size]
    else:
        if windowed:
            args += ["+set", "r_fullscreen", "0"]
        if os.name != "nt" and variant["engine"] == "uo":
            display = linux_custom_display_mode(game, variant, windowed)
            if display:
                # The UO renderer resolves the display mode before the
                # profile's custom dimensions take effect in Wine.
                width, height, fullscreen = display
                if not windowed:
                    args += ["+set", "r_fullscreen", fullscreen]
                args += ["+set", "r_mode", "-1", "+set", "r_mode_auto", "0",
                         "+set", "r_customwidth", width,
                         "+set", "r_customheight", height]
    if not isinstance(difficulty, int) or not 0 <= difficulty <= 3:
        raise ValueError("invalid difficulty")
    if type(expected_players) is not int or not 1 <= expected_players <= 4:
        raise ValueError("invalid expected player count")
    # Match both original native menu preset values before world creation.
    # Setting only the skill leaves health from a previous preset unchanged.
    args += ["+set", "g_gameskill", str(difficulty), "+set", "g_player_maxhealth",
             str((1200, 600, 300, 200)[difficulty]),
             "+set", "coop_expected_players", str(expected_players)]
    if map_name:
        if not re.fullmatch(r"[A-Za-z0-9_-]{1,63}", map_name):
            raise ValueError("invalid map name")
        args += ["+spmap", map_name]
    if host:
        args += ["+coopjoin", normalize_join_address(host)]
    if hosting:
        if not 1 <= port <= 65535:
            raise ValueError("invalid host port")
        args += ["+coophost", str(port)]
    env = launch_environment(game)
    env["CODCOOP_KEEP_HARDWARE_SETTINGS"] = "1"
    return args, env


def windows_software_gl(game):
    return (os.name == 'nt' and (game / 'opengl32.dll').is_file()
            and (game / 'libgallium_wgl.dll').is_file())


def video_config(game, path):
    try:
        data = resolve(game, path).read_text(errors="replace")
    except (OSError, ValueError):
        return {}
    return {key.lower(): value for key, value in re.findall(
        r'^[ \t]*seta?[ \t]+(r_mode|r_mode_auto|r_fullscreen|r_customwidth|r_customheight|coop_mesa_resolution)[ \t]+"?([-0-9x:]{1,23})"?[ \t]*$',
        data, re.MULTILINE | re.IGNORECASE)}


def linux_custom_display_mode(game, variant, windowed):
    profile = variant["fs_game"] or "uo"
    values = video_config(game, f"{profile}/uoconfig.cfg")
    if values.get("r_mode") != "-1" or values.get("r_mode_auto") != "0":
        return None
    fullscreen = "0" if windowed else values.get("r_fullscreen")
    if fullscreen not in ("0", "1"):
        return None
    width, height = values.get("r_customwidth", ""), values.get("r_customheight", "")
    if all(re.fullmatch(r"[0-9]{3,5}", value) and int(value) >= 100 for value in (width, height)):
        return str(int(width)), str(int(height)), fullscreen
    return None


def windows_software_resolution(game, variant):
    import ctypes

    # Mode indices printed by the supported CoDSP and CoDUOSP renderers.
    stock_modes = ((320, 240), (400, 300), (512, 384), (640, 480), (800, 600),
                   (960, 720), (1024, 768), (1152, 864), (1280, 1024),
                   (1600, 1200), (2048, 1536), (856, 480), (1920, 1200))
    metrics = ctypes.windll.user32.GetSystemMetrics
    # Win32 client-area metrics for the primary display.
    available = (metrics(16), metrics(17))
    if min(available) <= 0:
        available = (1280, 720)
    roots = [variant["fs_game"]] if variant["fs_game"] else []
    roots.extend(("uo", "Main") if variant["engine"] == "uo" else ("Main",))
    configs = (video_config(game, f"{root}/{config}")
               for root in roots for config in ("uoconfig.cfg", "config.cfg"))
    for values in configs:
        try:
            mode = int(values.get("r_mode", "-1"))
            custom = (int(values.get("r_customwidth", "0")), int(values.get("r_customheight", "0")))
        except ValueError:
            continue
        if 0 <= mode < len(stock_modes):
            requested = stock_modes[mode]
        else:
            requested = custom
            saved = re.fullmatch(r'([0-9]{3,5})x([0-9]{3,5}):([0-9]{3,5})x([0-9]{3,5})',
                                 values.get("coop_mesa_resolution", ""))
            if mode == -1 and saved:
                wanted_width, wanted_height, applied_width, applied_height = map(int, saved.groups())
                if custom == (applied_width, applied_height) and wanted_width >= applied_width and wanted_height >= applied_height:
                    requested = (wanted_width, wanted_height)
        if not all(100 <= dimension <= 99999 for dimension in requested):
            continue
        width, height = requested
        scale = min(1, available[0] / width, available[1] / height)
        return requested, (max(1, round(width * scale)), max(1, round(height * scale)))
    return available, available


def launch_environment(game):
    env = external_environment()
    if os.name != 'nt':
        env["WINEDLLOVERRIDES"] = env.get("WINEDLLOVERRIDES", "") + ";ddraw=n,b"
        env["__GL_ExtensionStringVersion"] = "15000"
        env["MESA_EXTENSION_MAX_YEAR"] = "2003"
    elif windows_software_gl(game):
        # The Windows software OpenGL stack used in the VM needs the 2005 extensions.
        env.setdefault('MESA_EXTENSION_MAX_YEAR', '2005')
        env.setdefault('GALLIUM_DRIVER', 'llvmpipe')
    return env


def engine_is_running(executable):
    if os.name == 'nt':
        powershell = (Path(os.environ.get('SystemRoot', r'C:\Windows')) /
                      'System32/WindowsPowerShell/v1.0/powershell.exe')
        name = executable.name.replace("'", "''")
        query = (
            "$ErrorActionPreference = 'Stop'; "
            "[Console]::OutputEncoding = [Text.UTF8Encoding]::new(); "
            f"$p = @(Get-CimInstance Win32_Process -Filter \"Name = '{name}'\" | "
            "ForEach-Object { [string]$_.ExecutablePath }); "
            "ConvertTo-Json -InputObject $p -Compress"
        )
        result = subprocess.run(
            [str(powershell), '-NoProfile', '-NonInteractive', '-Command', query],
            capture_output=True, timeout=8, creationflags=subprocess.CREATE_NO_WINDOW,
        )
        if result.returncode:
            return True
        try:
            paths = json.loads(result.stdout)
        except (ValueError, UnicodeError):
            return True
        return not isinstance(paths, list) or any(
            not isinstance(path, str) or not path or PureWindowsPath(path) == PureWindowsPath(executable)
            for path in paths)
    if not sys.platform.startswith('linux'):
        return True
    for process in Path('/proc').iterdir():
        if not process.name.isdecimal():
            continue
        try:
            name = (process / 'comm').read_text().strip()
        except (OSError, UnicodeError):
            continue
        if name.casefold() != executable.name.casefold():
            continue
        try:
            first_arg = os.fsdecode((process / 'cmdline').read_bytes().split(b'\0', 1)[0])
            if os.path.isabs(first_arg):
                if Path(first_arg).resolve() == executable:
                    return True
                continue
            wine_path = PureWindowsPath(first_arg)
            if wine_path.drive.casefold() == 'z:':
                candidate = Path('/', *wine_path.parts[1:])
                if candidate.is_file() and candidate.resolve() != executable:
                    continue
            return True
        except (FileNotFoundError, ProcessLookupError):
            continue
        except OSError:
            return True
    return False


def archive_exit_marker(game, command, stopping=None):
    """Set aside the legacy crash marker before starting the same engine."""
    game = Path(game).resolve()
    executable = next((path for path in map(Path, command) if
                       path.parent.resolve() == game and
                       path.name.casefold() in {'codsp.exe', 'coduosp.exe'}), None)
    if executable is None:
        return False
    marker = game / ('__' + executable.stem)
    try:
        if (not marker.is_file() or marker.is_symlink() or engine_is_running(executable)
                or (stopping is not None and stopping.is_set())):
            return False
        marker.replace(game / 'coop' / (marker.name + '.last-unclean-exit'))
    except (OSError, subprocess.TimeoutExpired):
        return False
    return True


def launch(game, variant_id, runner=None, host=None, map_name=None):
    args, env = launch_arguments(game, variant_id, runner, host, map_name)
    if archive_exit_marker(game, args):
        print("The game was interrupted last time. Starting with your current settings.", flush=True)
    return spawn_owned(args, cwd=game, env=env).wait()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("check", "seal", "prepare", "launch"))
    parser.add_argument("--game", required=True, type=Path)
    parser.add_argument("--variant", default="sp_improved")
    parser.add_argument("--runner", help="Wine/Proton command, parsed without a shell")
    parser.add_argument("--host")
    parser.add_argument("--map", dest="map_name")
    parser.add_argument("--quick", action="store_true", help="reuse a verified, unchanged installation")
    args = parser.parse_args(argv)
    try:
        if args.action == "check":
            result = check_installation(args.game, quick=args.quick)
            print(json.dumps(result, indent=2))
            return 0 if result["ok"] else 1
        if args.action == "seal":
            seal_and_prepare(args.game, args.variant)
        elif args.action == "prepare":
            prepare(args.game, args.variant)
        else:
            return launch(args.game, args.variant, args.runner, args.host, args.map_name)
        print("CoDCoop: " + args.action + " complete")
        return 0
    except (OSError, ValueError, KeyError) as error:
        print("CoDCoop: " + str(error), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
