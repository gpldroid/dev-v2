(() => {
  "use strict";

  function fallbackCopy(text) {
    const field = document.createElement("textarea");
    field.value = text;
    field.setAttribute("readonly", "");
    field.style.position = "fixed";
    field.style.opacity = "0";
    document.body.appendChild(field);
    field.select();
    const copied = document.execCommand("copy");
    field.remove();
    return copied;
  }

  function addCopyButtons() {
    document.querySelectorAll(".content pre").forEach((pre) => {
      const code = pre.querySelector("code");
      if (!code || pre.querySelector(".code-copy-button")) return;

      pre.classList.add("code-block-copy");
      const button = document.createElement("button");
      button.type = "button";
      button.className = "code-copy-button";
      button.textContent = "نسخ";
      button.setAttribute("aria-label", "نسخ المثال البرمجي");
      button.addEventListener("click", async () => {
        const value = code.innerText;
        let copied = false;
        try {
          if (navigator.clipboard && window.isSecureContext) {
            await navigator.clipboard.writeText(value);
            copied = true;
          } else {
            copied = fallbackCopy(value);
          }
        } catch (_error) {
          copied = fallbackCopy(value);
        }
        button.textContent = copied ? "تم النسخ" : "تعذر النسخ";
        button.classList.toggle("is-copied", copied);
        button.setAttribute("aria-label", copied ? "تم نسخ المثال البرمجي" : "تعذر نسخ المثال البرمجي");
        window.setTimeout(() => {
          button.textContent = "نسخ";
          button.classList.remove("is-copied");
          button.setAttribute("aria-label", "نسخ المثال البرمجي");
        }, 1800);
      });
      pre.appendChild(button);
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", addCopyButtons, { once: true });
  } else {
    addCopyButtons();
  }
})();
