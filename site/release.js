"use strict";

const latest = document.querySelector("[data-release]");
const repository = "benjarogit/CoDCoop";
const releasePrefix = `https://github.com/${repository}/releases/`;
const german = document.documentElement.lang === "de";
const numberFormat = new Intl.NumberFormat(german ? "de-DE" : "en");

async function refreshRelease() {
  const response = await fetch(`https://api.github.com/repos/${repository}/releases/latest`, {
    signal: AbortSignal.timeout(5000),
    headers: { Accept: "application/vnd.github+json" },
  });
  if (!response.ok) return;

  const release = await response.json();
  if (release.draft || release.prerelease || typeof release.tag_name !== "string" ||
      !release.tag_name || !validReleaseURL(release.html_url, "tag/") ||
      !Array.isArray(release.assets)) return;

  latest.href = release.html_url;
  latest.textContent = german ? `Release ${release.tag_name} auf GitHub` : `Release ${release.tag_name} on GitHub`;
  const suiteVersion = document.querySelector("[data-suite-version]")?.textContent.trim();
  const suiteNote = document.querySelector("[data-suite-note]");
  if (suiteNote && suiteVersion && release.tag_name.replace(/^v/, "") !== suiteVersion) {
    suiteNote.textContent = german
      ? `Nächste Version ${suiteVersion} in Test.`
      : `Next version ${suiteVersion} in testing.`;
    suiteNote.hidden = false;
  } else if (suiteNote) {
    suiteNote.hidden = true;
  }
  const notes = document.querySelector("[data-release-summary]");
  const summary = releaseSummary(release.body);
  if (notes && summary) {
    notes.textContent = summary;
    notes.hidden = false;
  }

  const published = new Date(release.published_at ?? NaN);
  if (Number.isFinite(published.getTime())) {
    const date = document.querySelector("[data-release-date]");
    date.textContent = new Intl.DateTimeFormat(german ? "de-DE" : "en", {
      dateStyle: "medium",
      timeZone: "UTC",
    }).format(published);
    date.hidden = false;
  }

  for (const link of document.querySelectorAll("[data-asset]")) {
    const asset = release.assets.find(({name, browser_download_url}) =>
      name === link.dataset.asset && validReleaseURL(browser_download_url, "download/"));
    link.href = asset ? asset.browser_download_url : release.html_url;
    const counter = link.querySelector("[data-download-count]");
    if (counter && Number.isSafeInteger(asset?.download_count) && asset.download_count >= 0) {
      const count = asset.download_count;
      counter.textContent = `${numberFormat.format(count)} ${count === 1 ? "Download" : "Downloads"}`;
      counter.hidden = false;
    }
    if (!asset) {
      const label = link.querySelector(".download-label") ?? link;
      label.textContent = german ? "Release öffnen" : "Open release";
    }
  }
}

function releaseSummary(body) {
  if (typeof body !== "string") return "";
  const heading = new RegExp(`^##[ \\t]+${german ? "Deutsch" : "English"}[ \\t]*$`, "im");
  const match = heading.exec(body);
  if (!match) return "";
  const paragraph = body.slice(match.index + match[0].length).trim().split(/\r?\n\s*\r?\n/, 1)[0];
  if (!paragraph || /^[-#`]/.test(paragraph)) return "";
  return paragraph.replace(/\[([^\]]+)\]\([^)]+\)/g, "$1").replace(/\*\*|`/g, "")
    .replace(/\s+/g, " ").trim().slice(0, 500);
}

function validReleaseURL(url, path) {
  return typeof url === "string" && url.startsWith(releasePrefix + path);
}

refreshRelease().catch(() => {
  // GitHub's stable latest-release links also work without the API.
});
