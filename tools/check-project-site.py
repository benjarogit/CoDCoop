#!/usr/bin/env python3
"""Check the generated Pages artifact for broken links, assets and versions."""

import argparse
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
GUIDES = {
    "setup": "guide/",
    "connect": "guide/connect/",
    "linux": "guide/linux/",
}
RELEASE_ASSETS = (
    "Install-CoD-Coop-Windows-x86_64.zip",
    "Install-CoD-Coop-Linux-x86_64.AppImage",
    "SHA256SUMS",
)
PERSONAL_PATHS = ("/home/benny", "/mnt/intern-1tb", "/mnt/daten", ".cod-work")


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.ids = set()
        self.assets = []
        self.images = []

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if attributes.get("id"):
            self.ids.add(attributes["id"])
        if tag == "a" and attributes.get("name"):
            self.ids.add(attributes["name"])
        if attributes.get("data-asset"):
            self.assets.append((attributes["data-asset"], attributes.get("href", "")))
        if tag == "img" and attributes.get("src"):
            self.images.append(attributes["src"])
        for key in ("href", "src"):
            value = attributes.get(key)
            if value:
                self.links.append((tag, key, value))


def read_page(path):
    parser = Page()
    parser.feed(path.read_text(encoding="utf-8", errors="replace"))
    return parser


def resolve(root, page, target):
    split = urlsplit(target)
    path = unquote(split.path)
    if not path:
        candidate = page
    elif path.startswith("/"):
        candidate = root / path.lstrip("/")
    else:
        candidate = (page.parent / path).resolve()
    if candidate.is_dir():
        candidate = candidate / "index.html"
    return candidate, unquote(split.fragment)


def check_links(root, pages, errors):
    for page, parsed in pages.items():
        for tag, attribute, target in parsed.links:
            split = urlsplit(target)
            if split.scheme or split.netloc or target.startswith("//"):
                continue
            if target.startswith("javascript:") or target.startswith("mailto:"):
                continue
            candidate, fragment = resolve(root, page, target)
            if not candidate.is_file():
                errors.append(f"{page.relative_to(root)}: missing target {target!r}")
                continue
            if fragment and candidate.suffix.lower() == ".html":
                target_page = pages.get(candidate)
                if target_page is None:
                    target_page = read_page(candidate)
                if fragment not in target_page.ids:
                    errors.append(
                        f"{page.relative_to(root)}: missing anchor #{fragment} in "
                        f"{candidate.relative_to(root)}"
                    )


def check_required_pages(root, pages, errors):
    required = ["index.html", "de/index.html"]
    for language in ("", "de/"):
        for guide in GUIDES.values():
            required.append(f"{language}{guide}index.html")
    for name in required:
        path = root / name
        if not path.is_file():
            errors.append(f"missing required page {name}")
        elif path not in pages:
            errors.append(f"required page not parsed {name}")


def check_release_assets(root, pages, errors):
    for language in ("", "de"):
        path = root / (f"{language}/index.html" if language else "index.html")
        if not path.is_file():
            continue
        parsed = pages[path]
        found = {name: href for name, href in parsed.assets}
        for name in RELEASE_ASSETS:
            if name not in found:
                errors.append(f"{path.relative_to(root)}: missing data-asset {name}")
                continue
            expected = f"https://github.com/benjarogit/CoDCoop/releases/latest/download/{name}"
            if found[name] != expected:
                errors.append(
                    f"{path.relative_to(root)}: {name} fallback is {found[name]!r}, "
                    f"expected {expected!r}"
                )
        if not parsed.assets:
            errors.append(f"{path.relative_to(root)}: no release download assets")


def check_images(root, pages, errors):
    for page, parsed in pages.items():
        for source in parsed.images:
            split = urlsplit(source)
            if split.scheme or split.netloc or source.startswith("//"):
                continue
            candidate, _ = resolve(root, page, source)
            if not candidate.is_file():
                errors.append(f"{page.relative_to(root)}: missing image {source!r}")
                continue
            data = candidate.read_bytes()[:12]
            if candidate.suffix.lower() == ".png" and not data.startswith(b"\x89PNG"):
                errors.append(f"{candidate.relative_to(root)}: not a PNG")
            if candidate.suffix.lower() in (".jpg", ".jpeg") and not data.startswith(b"\xff\xd8"):
                errors.append(f"{candidate.relative_to(root)}: not a JPEG")
            if candidate.stat().st_size == 0:
                errors.append(f"{candidate.relative_to(root)}: empty image")


def check_screenshot_manifest(root, errors):
    manifest = ROOT / "docs/screenshots/manifest.json"
    if not manifest.is_file():
        errors.append("missing docs/screenshots/manifest.json")
        return
    try:
        data = json.loads(manifest.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        errors.append(f"docs/screenshots/manifest.json: {error}")
        return
    if not isinstance(data.get("launcher_build"), str) or not data["launcher_build"]:
        errors.append("screenshots manifest: launcher_build must be set")
    if not isinstance(data.get("suite_version"), str) or not data["suite_version"]:
        errors.append("screenshots manifest: suite_version must be set")
    captures = data.get("captures")
    if not isinstance(captures, list) or not captures:
        errors.append("screenshots manifest: captures must be a non-empty list")
        return
    seen = set()
    for entry in captures:
        if not isinstance(entry, dict):
            errors.append("screenshots manifest: capture entries must be objects")
            continue
        name = entry.get("file")
        screen = entry.get("screen")
        language = entry.get("language")
        if not isinstance(name, str) or not name:
            errors.append("screenshots manifest: capture file must be set")
            continue
        if not (ROOT / "docs/screenshots" / name).is_file():
            errors.append(f"screenshots manifest: missing file {name}")
        key = (screen, language)
        if key in seen:
            errors.append(f"screenshots manifest: duplicate {screen}/{language}")
        seen.add(key)
        if language not in ("en", "de", "both"):
            errors.append(f"screenshots manifest: invalid language for {name}")
        if not isinstance(entry.get("captured"), str) or not re.fullmatch(
            r"\d{4}-\d{2}-\d{2}", entry["captured"]
        ):
            errors.append(f"screenshots manifest: captured date for {name}")


def check_personal_paths(root, pages, errors):
    for page in pages:
        text = page.read_text(encoding="utf-8", errors="replace")
        for marker in PERSONAL_PATHS:
            if marker in text:
                errors.append(f"{page.relative_to(root)}: private path {marker!r}")


def check_guide_parity(root, pages, errors):
    for topic, path in GUIDES.items():
        english = read_page(root / f"{path}index.html")
        german = read_page(root / f"de/{path}index.html")
        en_headings = len(re.findall(r"<h2\b", (root / f"{path}index.html").read_text()))
        de_headings = len(re.findall(r"<h2\b", (root / f"de/{path}index.html").read_text()))
        if en_headings != de_headings:
            errors.append(
                f"guide/{topic}: English has {en_headings} sections, German has {de_headings}"
            )
        if not english.ids or not german.ids:
            errors.append(f"guide/{topic}: no anchor ids generated")


def check_versions(errors):
    variants = json.loads((ROOT / "content/variants.json").read_text(encoding="utf-8"))
    version = variants.get("suite_version")
    if not isinstance(version, str) or not re.fullmatch(r"\d+\.\d+\.\d+", version):
        errors.append("content/variants.json: invalid suite_version")
        return
    if not (ROOT / f"docs/release-{version}.md").is_file():
        errors.append(f"missing release notes docs/release-{version}.md")
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8", errors="replace")
    if version not in changelog:
        errors.append(f"CHANGELOG.md does not mention suite version {version}")


def main():
    arguments = argparse.ArgumentParser(description=__doc__)
    arguments.add_argument("site", type=Path, help="Generated Pages directory")
    arguments.add_argument("--quiet", action="store_true")
    options = arguments.parse_args()
    root = options.site.resolve()
    if not root.is_dir():
        arguments.error(f"not a directory: {root}")

    pages = {
        path: read_page(path) for path in root.rglob("*.html") if path.is_file()
    }
    errors = []
    check_required_pages(root, pages, errors)
    check_links(root, pages, errors)
    check_release_assets(root, pages, errors)
    check_images(root, pages, errors)
    check_screenshot_manifest(root, errors)
    check_personal_paths(root, pages, errors)
    check_guide_parity(root, pages, errors)
    check_versions(errors)

    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        print(f"{len(errors)} site check error(s)", file=sys.stderr)
        return 1
    if not options.quiet:
        print(f"site check passed: {len(pages)} pages")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
