(() => {
  "use strict";
  for (const link of document.querySelectorAll("link[data-deferred-style]")) {
    link.media = "all";
    link.removeAttribute("data-deferred-style");
  }
})();
