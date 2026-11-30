#!/usr/bin/env python3
"""Check the repository for stale duplicates, drift and broken documentation.

This is the native hygiene gate. Orqen only discovers a project and reports
required inputs; it does not look for duplicated files, stale documents or
version drift. Those checks live here and run in CI.

Checks that fail the gate:

- two tracked files with identical content
- tracked editor leftovers (``.bak``, ``.orig``, ``.rej``, ``.tmp``, ``~``)
- the changelog's newest version differs from the suite version, or is still
  marked as unreleased
- a missing or mismatched release-notes file for the suite version
- a missing German/English counterpart for a guide
- a relative Markdown link that points at no existing file

Checks that only warn unless ``--strict`` is used:

- private absolute home paths in tracked files
- links into ``run/`` whose target is absent on this host
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LEGACY_MARKERS = (
    "/mnt/intern-1tb/.cod-work/CoDCoop",
)
PRIVATE_MARKERS = (
    "/home/benny",
)
LEFTOVER_SUFFIXES = (".bak", ".orig", ".rej", ".tmp", ".swp", "~")
# License texts that are identical by design and must both ship: SPDX distinguishes
# "GPL-2.0-only" from "GPL-2.0-or-later" while the licence body is the same text.
ALLOWED_DUPLICATES = (
    frozenset(
        {
            "third_party/gui/qt-license-texts/GPL-2.0-only.txt",
            "third_party/gui/qt-license-texts/GPL-2.0-or-later.txt",
        }
    ),
)
# The site and hygiene checks carry private paths as detection patterns, not as data.
MARKER_GUARD_FILES = ("tools/check-project-site.py", "tools/check-repo-hygiene.py")
LEFTOVER_NAMES = (".DS_Store", "Thumbs.db")
# docs/evidence holds verbatim QA output cited by the documents. Identical
# result files, absolute paths from the recording host and old markers are
# expected there: it is a record, not source.
ARCHIVED_EVIDENCE = "docs/evidence/"
LINK = re.compile(r"\[[^\]]*\]\(\s*(<[^>]+>|[^)\s]+)(?:\s+\"[^\"]*\")?\s*\)")
VERSION_HEADING = re.compile(r"^##\s+(\d+\.\d+\.\d+)", re.MULTILINE)


def tracked_paths(root: Path) -> list[str]:
    output = subprocess.run(
        ["git", "ls-files", "-z"], cwd=root, check=True, capture_output=True
    ).stdout
    return sorted(name for name in output.decode().split("\0") if name)


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def duplicate_paths(contents: dict[str, bytes]) -> list[list[str]]:
    groups: dict[str, list[str]] = {}
    for name, data in contents.items():
        if name.startswith(ARCHIVED_EVIDENCE):
            continue
        groups.setdefault(digest(data), []).append(name)
    return sorted(
        (
            sorted(names)
            for names in groups.values()
            if len(names) > 1 and frozenset(names) not in ALLOWED_DUPLICATES
        ),
        key=lambda names: names[0],
    )


def leftover_paths(paths: list[str]) -> list[str]:
    found = []
    for name in paths:
        if name.startswith(ARCHIVED_EVIDENCE):
            continue
        base = name.rsplit("/", 1)[-1]
        if base in LEFTOVER_NAMES or base.endswith(LEFTOVER_SUFFIXES):
            found.append(name)
    return sorted(found)


def suite_version(root: Path) -> str:
    manifest = json.loads((root / "content/variants.json").read_text())
    version = manifest.get("suite_version")
    if not isinstance(version, str) or not re.fullmatch(r"\d+\.\d+\.\d+", version):
        raise ValueError("content/variants.json has no usable suite_version")
    return version


def version_issues(changelog: str, version: str) -> list[str]:
    match = VERSION_HEADING.search(changelog)
    if not match:
        return ["CHANGELOG.md has no version heading"]
    issues = []
    newest = match.group(1)
    if newest != version:
        issues.append(
            f"CHANGELOG.md newest version is {newest}, suite version is {version}"
        )
    heading = changelog[match.start():changelog.find("\n", match.start())]
    if "unreleased" in heading.lower() or "in entwicklung" in heading.lower():
        issues.append(
            f"CHANGELOG.md marks version {newest} as unreleased although it is the suite version"
        )
    return issues


def release_notes_issues(root: Path, version: str) -> list[str]:
    path = root / f"docs/release-{version}.md"
    if not path.is_file():
        return [f"missing release notes docs/release-{version}.md"]
    first = path.read_text(encoding="utf-8", errors="replace").splitlines()[:1]
    if not first or version not in first[0]:
        return [f"docs/release-{version}.md does not start with the version"]
    return []


def guide_topics(root: Path) -> list[str]:
    """Read the guide topic keys without importing (and thus running) the site builder."""
    script = root / "tools/build-project-site.py"
    if not script.is_file():
        return []
    tree = ast.parse(script.read_text(encoding="utf-8"))
    for node in tree.body:
        if not isinstance(node, ast.Assign):
            continue
        if not any(isinstance(t, ast.Name) and t.id == "GUIDES" for t in node.targets):
            continue
        if isinstance(node.value, ast.Dict):
            return sorted(
                str(key.value) for key in node.value.keys if isinstance(key, ast.Constant)
            )
    return []


def pair_issues(paths: list[str], topics: list[str]) -> list[str]:
    issues = []
    tracked = set(paths)
    for topic in topics:
        english, german = f"docs/{topic}.md", f"docs/{topic}.de.md"
        if english not in tracked:
            issues.append(f"missing guide {english}")
        if german not in tracked:
            issues.append(f"missing guide {german}")
    for name in paths:
        if not name.startswith("docs/") or not name.endswith(".de.md"):
            continue
        if name[len("docs/"):-len(".de.md")] not in topics:
            continue
    return issues


def link_targets(text: str) -> list[str]:
    targets = []
    for raw in LINK.findall(text):
        target = raw[1:-1] if raw.startswith("<") and raw.endswith(">") else raw
        url = urlsplit(target)
        if url.scheme or url.netloc or not url.path:
            continue
        targets.append(unquote(url.path))
    return targets


def link_issues(root: Path, name: str, text: str) -> tuple[list[str], list[str]]:
    errors, warnings = [], []
    base = (root / name).parent
    for target in link_targets(text):
        if target.startswith("/"):
            errors.append(f"{name}: absolute link {target}")
            continue
        normalised = (base / target).as_posix()
        parts = Path(normalised).parts
        if any(part == "run" for part in parts):
            if not (root / normalised).exists():
                warnings.append(f"{name}: evidence target missing {target}")
            continue
        if normalised.startswith("../") and not (root / normalised).resolve().is_relative_to(root):
            errors.append(f"{name}: link leaves the repository {target}")
            continue
        if not (base / target).exists():
            errors.append(f"{name}: broken link {target}")
    return errors, warnings


def marker_issues(
    contents: dict[str, bytes],
    markers: tuple[str, ...],
    skip_files: tuple[str, ...] = (),
) -> list[str]:
    issues = []
    for name, data in contents.items():
        if name in skip_files or name.startswith(ARCHIVED_EVIDENCE):
            continue
        if not name.endswith((".md", ".json", ".yml", ".yaml", ".py", ".sh", ".txt")):
            continue
        text = data.decode("utf-8", errors="replace")
        for marker in markers:
            if marker in text:
                issues.append(f"{name}: contains {marker}")
    return issues


def audit(root: Path) -> dict[str, list[str]]:
    paths = tracked_paths(root)
    contents = {name: (root / name).read_bytes() for name in paths}
    version = suite_version(root)
    errors: list[str] = []
    warnings: list[str] = []

    for names in duplicate_paths(contents):
        errors.append("identical content: " + " = ".join(names))
    errors.extend(f"leftover file: {name}" for name in leftover_paths(paths))
    errors.extend(version_issues(contents.get("CHANGELOG.md", b"").decode(), version))
    errors.extend(release_notes_issues(root, version))
    errors.extend(pair_issues(paths, guide_topics(root)))
    errors.extend(
        f"legacy marker: {item}"
        for item in marker_issues(contents, LEGACY_MARKERS, MARKER_GUARD_FILES)
    )

    for name in paths:
        if not name.endswith(".md"):
            continue
        text = contents[name].decode("utf-8", errors="replace")
        link_errors, link_warnings = link_issues(root, name, text)
        errors.extend(link_errors)
        warnings.extend(link_warnings)

    warnings.extend(
        f"private path: {item}"
        for item in marker_issues(contents, PRIVATE_MARKERS, MARKER_GUARD_FILES)
    )
    return {"errors": sorted(set(errors)), "warnings": sorted(set(warnings)), "version": version}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--json", action="store_true", help="machine readable result")
    parser.add_argument("--strict", action="store_true", help="treat warnings as errors")
    args = parser.parse_args()
    report = audit(args.root.resolve())
    failed = bool(report["errors"]) or (args.strict and bool(report["warnings"]))
    if args.json:
        print(json.dumps({**report, "failed": failed}, indent=2))
    else:
        print(f"suite version: {report['version']}")
        for item in report["errors"]:
            print(f"ERROR   {item}")
        for item in report["warnings"]:
            print(f"WARNING {item}")
        print(
            f"hygiene check {'failed' if failed else 'passed'} "
            f"({len(report['errors'])} errors, {len(report['warnings'])} warnings)"
        )
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
