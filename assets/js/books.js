(() => {
  "use strict";

  const search = document.getElementById("bookSearch");
  const form = document.getElementById("booksSearchForm");
  const grid = document.getElementById("booksGrid");
  if (!(search instanceof HTMLInputElement) || !grid) return;

  const cards = Array.from(grid.querySelectorAll("[data-book-card]"));
  const status = document.getElementById("bookFilterStatus");
  const empty = document.getElementById("booksNoResults");

  const normalize = (value) => String(value || "").normalize("NFKD").toLocaleLowerCase("ar").trim();

  const filterBooks = () => {
    const query = normalize(search.value);
    let visible = 0;

    for (const card of cards) {
      const text = normalize(card.getAttribute("data-search"));
      const matches = !query || text.includes(query);
      card.hidden = !matches;
      if (matches) visible += 1;
    }

    if (status) status.textContent = `${visible} من ${cards.length} كتاب`;
    if (empty) empty.hidden = visible !== 0;
  };

  search.addEventListener("input", filterBooks);
  form?.addEventListener("submit", (event) => {
    event.preventDefault();
    filterBooks();
    search.focus();
  });
})();
