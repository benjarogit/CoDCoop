#!/usr/bin/env python3
"""Move the evidence a document cites out of the disposable QA trees.

The QA runs under ``run/`` hold complete game copies and are deleted after a
release. Everything the documentation cites is small: the referenced JSON,
log and screenshot files together are a few tens of megabytes. This tool
copies exactly those files into ``docs/evidence/<run-relative path>``,
rewrites the Markdown links and records a manifest with size and SHA-256.

After a successful run no document depends on ``run/`` anymore, so the QA
trees can be deleted. ``--check`` verifies that the archive is complete and
still matches the manifest; it never writes.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = Path("docs/evidence")
MANIFEST = ARCHIVE / "manifest.json"
RUN_LINK = re.compile(r"\]\(([^)\s]*?run/[^)\s]*?)\)")


def tracked_markdown(root: Path) -> list[str]:
    output = subprocess.run(
        ["git", "ls-files", "-z", "*.md"], cwd=root, check=True, capture_output=True
    ).stdout
    return [name for name in output.decode().split("\0") if name]


def split_target(target: str) -> tuple[str, str]:
    if target.startswith("<") and target.endswith(">"):
        target = target[1:-1]
    path, _, fragment = target.partition("#")
    return path, ("#" + fragment if fragment else "")


def relative_run_path(document: str, target: str) -> str | None:
    path, _ = split_target(target)
    if not path or path.startswith("http"):
        return None
    resolved = (ROOT / document).parent / path
    try:
        relative = resolved.resolve().relative_to(ROOT)
    except (OSError, ValueError):
        return None
    if relative.parts[:1] != ("run",) or len(relative.parts) < 2:
        return None
    return relative.as_posix()


def archived_path(run_path: str) -> Path:
    return ARCHIVE / run_path.split("/", 1)[1]


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def collect(root: Path) -> tuple[dict[str, list[tuple[str, str]]], list[str]]:
    """Map each run path to the documents that cite it."""
    references: dict[str, list[tuple[str, str]]] = {}
    missing: list[str] = []
    for document in tracked_markdown(root):
        text = (root / document).read_text(encoding="utf-8", errors="replace")
        for match in RUN_LINK.finditer(text):
            run_path = relative_run_path(document, match.group(1))
            if run_path is None:
                continue
            if not (root / run_path).exists():
                missing.append(f"{document}: {match.group(1)}")
                continue
            references.setdefault(run_path, []).append((document, match.group(1)))
    return references, missing


def new_link(document: str, run_path: str, fragment: str) -> str:
    target = (ROOT / archived_path(run_path)).resolve()
    start = (ROOT / document).parent
    return os.path.relpath(target, start).replace(os.sep, "/") + fragment


def apply(root: Path) -> int:
    references, missing = collect(root)
    if missing:
        for item in missing:
            print(f"ERROR missing evidence: {item}")
        return 1

    manifest = {}
    if (root / MANIFEST).exists():
        manifest = json.loads((root / MANIFEST).read_text())
    entries = {entry["run_path"]: entry for entry in manifest.get("files", [])}

    documents: dict[str, str] = {}
    for run_path, citations in sorted(references.items()):
        source = root / run_path
        target = root / archived_path(run_path)
        target.parent.mkdir(parents=True, exist_ok=True)
        if target.exists() and target.read_bytes() == source.read_bytes():
            pass
        else:
            target.write_bytes(source.read_bytes())
        entries[run_path] = {
            "run_path": run_path,
            "archived_path": archived_path(run_path).as_posix(),
            "bytes": target.stat().st_size,
            "sha256": digest(target),
            "cited_by": sorted({document for document, _ in citations}),
        }
        for document, original in citations:
            _, fragment = split_target(original)
            replacement = new_link(document, run_path, fragment)
            text = documents.get(document)
            if text is None:
                text = (root / document).read_text(encoding="utf-8")
            documents[document] = text.replace(f"]({original})", f"]({replacement})")

    for document, text in documents.items():
        (root / document).write_text(text, encoding="utf-8")

    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    (root / MANIFEST).write_text(
        json.dumps(
            {
                "description": (
                    "Evidence cited by the documentation, copied out of the "
                    "disposable QA trees under run/."
                ),
                "files": [entries[key] for key in sorted(entries)],
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    print(
        f"archived {len(references)} evidence files "
        f"({sum(entry['bytes'] for entry in entries.values()) / 1e6:.1f} MB) "
        f"cited by {len(documents)} documents"
    )
    return 0


def check(root: Path) -> int:
    if not (root / MANIFEST).exists():
        print("ERROR docs/evidence/manifest.json is missing")
        return 1
    manifest = json.loads((root / MANIFEST).read_text())
    problems = 0
    for entry in manifest["files"]:
        path = root / entry["archived_path"]
        if not path.is_file():
            print(f"ERROR missing archived evidence: {entry['archived_path']}")
            problems += 1
            continue
        if path.stat().st_size != entry["bytes"]:
            print(f"ERROR size changed: {entry['archived_path']}")
            problems += 1
        elif digest(path) != entry["sha256"]:
            print(f"ERROR hash changed: {entry['archived_path']}")
            problems += 1
    references, missing = collect(root)
    for item in missing:
        print(f"ERROR missing evidence: {item}")
        problems += 1
    archived = {entry["run_path"] for entry in manifest["files"]}
    for run_path in sorted(set(references) - archived):
        print(f"ERROR cited but not archived: {run_path}")
        problems += 1
    print(
        f"evidence check {'failed' if problems else 'passed'} "
        f"({len(manifest['files'])} files, {problems} problems)"
    )
    return 1 if problems else 0


def main() -> int:
    global ROOT, ARCHIVE, MANIFEST
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--check", action="store_true", help="verify, do not write")
    args = parser.parse_args()
    root = args.root.resolve()
    ROOT = root
    return check(root) if args.check else apply(root)


if __name__ == "__main__":
    sys.exit(main())
