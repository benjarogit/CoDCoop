"use strict";

const german = document.documentElement.lang === "de";
const copyLabel = german ? "Kopieren" : "Copy";
const copied = german ? "Kopiert" : "Copied";
const selected = german ? "Befehl markiert. Kopiere ihn mit deiner Tastatur." : "Command selected. Copy it with your keyboard.";

for (const code of document.querySelectorAll(".guide-article pre > code")) {
  const block = code.parentElement;
  if (!code.textContent.trim()) continue;

  const controls = document.createElement("div");
  controls.className = "code-controls";
  const status = document.createElement("span");
  status.setAttribute("role", "status");
  status.setAttribute("aria-atomic", "true");
  const button = document.createElement("button");
  button.type = "button";
  button.textContent = copyLabel;
  controls.append(status, button);
  block.before(controls);

  let reset;
  button.addEventListener("click", async () => {
    clearTimeout(reset);
    try {
      await navigator.clipboard.writeText(code.textContent);
      status.textContent = copied;
    } catch {
      const range = document.createRange();
      range.selectNodeContents(code);
      const selection = window.getSelection();
      selection.removeAllRanges();
      selection.addRange(range);
      status.textContent = selected;
    }
    reset = setTimeout(() => { status.textContent = ""; }, 4500);
  });
}

const article = document.querySelector(".guide-article");

function headingForHash(hash) {
  try {
    const heading = document.getElementById(decodeURIComponent(hash.slice(1)));
    return article?.contains(heading) && heading.matches("h2, h3") ? heading : null;
  } catch {
    return null;
  }
}

const sections = [...document.querySelectorAll("[data-guide-contents] a")].map(link => ({
  link,
  heading: headingForHash(link.hash),
})).filter(({ heading }) => heading);
let currentSection = null;
let frame = 0;

function sectionAt(line) {
  let active = null;
  for (const section of sections) {
    if (section.heading.getBoundingClientRect().top > line) break;
    active = section;
  }
  return active;
}

function updateCurrentSection() {
  frame = 0;
  const scrolling = document.scrollingElement;
  const viewport = scrolling.clientHeight;
  const atEnd = scrolling.scrollTop > 0 && scrolling.scrollTop + viewport >= scrolling.scrollHeight - 2;
  const target = headingForHash(location.hash);
  const targetTop = target?.getBoundingClientRect().top;
  const anchorLine = target ? parseFloat(getComputedStyle(target).scrollMarginTop) + 2 : 0;
  // A lower heading may be visible but unable to align to the top at page end.
  const atTarget = target && targetTop >= -2 && (targetTop <= anchorLine || (atEnd && targetTop < viewport));
  const active = atTarget ? sectionAt(targetTop + 1)
    : atEnd ? sections[sections.length - 1]
    : sectionAt(Math.min(viewport * 0.25, 240));
  const next = active?.link ?? null;
  if (next === currentSection) return;

  currentSection?.removeAttribute("aria-current");
  next?.setAttribute("aria-current", "location");
  currentSection = next;
}

function queueCurrentSection() {
  if (!frame) frame = requestAnimationFrame(updateCurrentSection);
}

if (article && sections.length) {
  window.addEventListener("scroll", queueCurrentSection, { passive: true });
  window.addEventListener("resize", queueCurrentSection);
  window.addEventListener("hashchange", queueCurrentSection);
  new ResizeObserver(queueCurrentSection).observe(article);
  queueCurrentSection();
}
