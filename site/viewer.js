"use strict";

if ("HTMLDialogElement" in window && typeof HTMLDialogElement.prototype.showModal === "function") {
  const german = document.documentElement.lang === "de";
  const dialog = document.createElement("dialog");
  dialog.className = "image-viewer";
  dialog.setAttribute("aria-label", german ? "Bildbetrachter" : "Image viewer");

  const form = document.createElement("form");
  form.method = "dialog";
  const close = document.createElement("button");
  close.textContent = german ? "Schließen" : "Close";
  close.autofocus = true;
  form.append(close);

  const fullImage = document.createElement("img");
  const caption = document.createElement("p");
  dialog.append(form, fullImage, caption);
  document.body.append(dialog);

  let opener;
  dialog.addEventListener("close", () => {
    opener?.focus();
    fullImage.removeAttribute("src");
  });
  dialog.addEventListener("click", (event) => {
    if (event.target === dialog) {
      const bounds = dialog.getBoundingClientRect();
      if (event.clientX < bounds.left || event.clientX > bounds.right ||
          event.clientY < bounds.top || event.clientY > bounds.bottom) dialog.close();
    }
  });

  for (const image of document.querySelectorAll(".screen img, .guide-article img")) {
    let link = image.closest("a");
    if (!link) {
      link = document.createElement("a");
      link.href = image.src;
      image.before(link);
      link.append(image);
    }
    link.addEventListener("click", (event) => {
      if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      opener = link;
      fullImage.src = image.currentSrc || image.src;
      fullImage.alt = image.alt;
      const description = image.closest("figure")?.querySelector("figcaption")?.textContent;
      caption.textContent = description || image.alt;
      caption.hidden = !caption.textContent;
      dialog.showModal();
    });
  }
}
