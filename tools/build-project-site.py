#!/usr/bin/env python3
"""Assemble the public Pages artifact from selected documentation and images."""

import argparse
from html import escape
import json
from pathlib import Path
import posixpath
import re
import shutil
from string import Template
from urllib.parse import quote, unquote, urlsplit

from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parents[1]
REPOSITORY = "https://github.com/benjarogit/CoDCoop/blob/master/"
FILES = {
    "index.html": "site/index.html",
    "de/index.html": "site/de/index.html",
    "site.css": "site/site.css",
    "release.js": "site/release.js",
    "viewer.js": "site/viewer.js",
    "guide.js": "site/guide.js",
    "assets/united-offensive.jpg": "site/assets/united-offensive.jpg",
    "assets/call-of-duty.jpg": "site/assets/call-of-duty.jpg",
    "assets/codcoop.png": "tools/codcoop-icon.png",
    "assets/launcher-en.png": "docs/screenshots/coop-launcher-host-en.png",
    "assets/launcher-de.png": "docs/screenshots/coop-launcher-host-de.png",
    "assets/launcher-join-en.png": "docs/screenshots/coop-launcher-join-en.png",
    "assets/launcher-join-de.png": "docs/screenshots/coop-launcher-join-de.png",
    "assets/launcher-tailscale-en.png": "docs/screenshots/coop-launcher-tailscale-en.png",
    "assets/launcher-tailscale-de.png": "docs/screenshots/coop-launcher-tailscale-de.png",
    "assets/anker-changed-files-en.png": "docs/screenshots/anker-changed-files-en.png",
    "assets/anker-changed-files-de.png": "docs/screenshots/anker-changed-files-de.png",
    "assets/launcher-starting.png": "docs/screenshots/launcher-starting.png",
    "assets/setup-windows-folder-en.png": "docs/screenshots/setup-windows-folder-en.png",
    "assets/setup-windows-folder-de.png": "docs/screenshots/setup-windows-folder-de.png",
    "assets/setup-windows-settings-en.png": "docs/screenshots/setup-windows-settings-en.png",
    "assets/setup-windows-settings-de.png": "docs/screenshots/setup-windows-settings-de.png",
    "assets/setup-linux-folder-en.png": "docs/screenshots/setup-linux-folder-en.png",
    "assets/setup-linux-folder-de.png": "docs/screenshots/setup-linux-folder-de.png",
    "assets/coop-training.jpg": "docs/screenshots/coop-training.jpg",
}
GUIDES = {
    "setup": ("", "Installation & first launch", "Installation & erster Start"),
    "connect": ("connect/", "Host & join", "Hosten & beitreten"),
    "linux": ("linux/", "Linux, Wine & Proton", "Linux, Wine & Proton"),
}
LOCALES = {
    "en": {
        "skip": "Skip to content", "start": "Home", "download": "Download",
        "main_navigation": "Main navigation", "guide_navigation": "Guides",
        "contents": "On this page", "other_label": "Deutsch",
    },
    "de": {
        "skip": "Zum Inhalt springen", "start": "Startseite", "download": "Download",
        "main_navigation": "Hauptnavigation", "guide_navigation": "Anleitungen",
        "contents": "Auf dieser Seite", "other_label": "English",
    },
}


def guide_path(language, topic):
    return ("de/" if language == "de" else "") + "guide/" + GUIDES[topic][0]


def guide_source(language, topic):
    return f"docs/{topic}{'.de' if language == 'de' else ''}.md"


def relative(target, current):
    return posixpath.relpath(target, start=current) + ("/" if target.endswith("/") else "")


def rewrite_reference(value, source, page, published):
    url = urlsplit(value)
    if url.scheme or url.netloc or not url.path:
        return value
    source_path = posixpath.normpath(posixpath.join(posixpath.dirname(source), unquote(url.path)))
    if source_path in published:
        target = relative(published[source_path], page)
    else:
        target = REPOSITORY + quote(source_path)
    suffix = ("?" + url.query if url.query else "") + ("#" + url.fragment if url.fragment else "")
    return target + suffix


def render_guide(parser, template, output, language, topic, published):
    source = guide_source(language, topic)
    page = guide_path(language, topic)
    other = "de" if language == "en" else "en"
    title_index = 1 if language == "en" else 2
    labels = {key: escape(value) for key, value in LOCALES[language].items()}
    headings = set()
    sections = []
    tokens = parser.parse((ROOT / source).read_text(encoding="utf-8"))
    title = GUIDES[topic][title_index]

    for index, token in enumerate(tokens):
        if token.type == "heading_open":
            label = tokens[index + 1].content
            slug = re.sub(r"[^\w\s-]", "", label.lower())
            slug = re.sub(r"\s+", "-", slug)
            anchor = slug
            number = 1
            while anchor in headings:
                anchor = f"{slug}-{number}"
                number += 1
            headings.add(anchor)
            token.attrSet("id", anchor)
            if token.tag == "h2":
                sections.append(f'<a href="#{escape(anchor)}">{escape(label)}</a>')
        for child in token.children or ():
            attribute = {"link_open": "href", "image": "src"}.get(child.type)
            if attribute:
                url = rewrite_reference(child.attrGet(attribute), source, page, published)
                child.attrSet(attribute, url)

    links = []
    for key, names in GUIDES.items():
        url = relative(guide_path(language, key), page)
        active = ' aria-current="page"' if key == topic else ""
        links.append(f'<a href="{url}"{active}>{escape(names[title_index])}</a>')

    html = template.substitute(
        **labels, language=language, other_language=other, title=escape(title),
        home=relative("./", page), landing=relative("de/" if language == "de" else "./", page),
        alternate=relative(guide_path(other, topic), page),
        toc="\n".join(sections), guide_links="\n".join(links),
        article=parser.renderer.render(tokens, parser.options, {}),
    )
    destination = output / page / "index.html"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(html, encoding="utf-8")


def copy_asset(target, source, output, suite_version):
    destination = output / target
    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.suffix.lower() == ".html":
        text = (ROOT / source).read_text(encoding="utf-8")
        destination.write_text(text.replace("{{suite_version}}", suite_version),
                               encoding="utf-8")
    else:
        shutil.copyfile(ROOT / source, destination)


def main():
    arguments = argparse.ArgumentParser(description=__doc__)
    arguments.add_argument("output", type=Path, help="New or empty output directory")
    output = arguments.parse_args().output.resolve()
    if output.exists() and (not output.is_dir() or any(output.iterdir())):
        arguments.error(f"Output must be a new or empty directory: {output}")

    suite_version = json.loads((ROOT / "content/variants.json").read_text(encoding="utf-8"))["suite_version"]
    for target, source in FILES.items():
        copy_asset(target, source, output, suite_version)
    (output / ".nojekyll").touch()

    published = {source: target for target, source in FILES.items()}
    published.update({guide_source(lang, topic): guide_path(lang, topic)
                      for lang in LOCALES for topic in GUIDES})
    template = Template((ROOT / "site/guide.html").read_text(encoding="utf-8"))
    parser = MarkdownIt("commonmark").enable("table")
    for language in LOCALES:
        for topic in GUIDES:
            render_guide(parser, template, output, language, topic, published)


if __name__ == "__main__":
    main()
