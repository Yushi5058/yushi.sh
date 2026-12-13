/* Progressive enhancement only: the page is complete without this file. */
(() => {
  /* ---- copy email ---- */
  const copyText = async (value) => {
    if (navigator.clipboard && window.isSecureContext) {
      try {
        await navigator.clipboard.writeText(value);
        return true;
      } catch {
        /* fall through to the textarea path */
      }
    }
    const field = document.createElement("textarea");
    field.value = value;
    field.setAttribute("readonly", "");
    field.style.position = "fixed";
    field.style.opacity = "0";
    document.body.append(field);
    field.select();
    let copied = false;
    try {
      copied = document.execCommand("copy");
    } catch {
      copied = false;
    }
    field.remove();
    return copied;
  };

  for (const button of document.querySelectorAll("[data-copy]")) {
    const status = button.parentElement?.querySelector(".copy__live");
    button.addEventListener("click", async () => {
      const value = button.dataset.copy;
      const copied = await copyText(value);

      if (!copied) {
        if (status) status.textContent = "Could not copy. Select the address manually.";
        return;
      }

      button.classList.add("is-copied");
      if (status) status.textContent = `${value} copied to clipboard.`;
      window.setTimeout(() => {
        button.classList.remove("is-copied");
        if (status) status.textContent = "";
      }, 1600);
    });
  }

  /* ---- current section in the nav ---- */
  const links = new Map();
  for (const link of document.querySelectorAll(".site-nav a")) {
    const href = link.getAttribute("href") || "";
    if (!href.startsWith("#")) continue;
    links.set(href.slice(1), link);
  }

  const sections = [...links.keys()]
    .map((id) => document.getElementById(id))
    .filter(Boolean);

  if (sections.length && "IntersectionObserver" in window) {
    const visible = new Set();
    const spy = new IntersectionObserver(
      (entries) => {
        for (const entry of entries) {
          if (entry.isIntersecting) visible.add(entry.target.id);
          else visible.delete(entry.target.id);
        }
        links.forEach((el) => el.removeAttribute("aria-current"));
        const current = sections.find((section) => visible.has(section.id));
        if (current) links.get(current.id)?.setAttribute("aria-current", "location");
      },
      { rootMargin: "-45% 0px -50% 0px" },
    );
    sections.forEach((section) => spy.observe(section));
  }
})();
