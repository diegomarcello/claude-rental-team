// Adds a copy button to code blocks. The site works without it.
const labels = document.documentElement.lang === "en"
  ? { copy: "Copy", done: "Copied", failed: "Failed" }
  : { copy: "Copiar", done: "Copiado", failed: "Falhou" };

if (navigator.clipboard) {
  for (const block of document.querySelectorAll("pre")) {
    const wrapper = document.createElement("div");
    wrapper.className = "code";
    block.replaceWith(wrapper);

    const button = document.createElement("button");
    button.type = "button";
    button.className = "copy";
    button.textContent = labels.copy;
    button.setAttribute("aria-live", "polite");
    button.addEventListener("click", async () => {
      try {
        await navigator.clipboard.writeText(block.textContent);
        button.textContent = labels.done;
      } catch {
        button.textContent = labels.failed;
      }
      setTimeout(() => { button.textContent = labels.copy; }, 2000);
    });

    wrapper.append(block, button);
  }
}
