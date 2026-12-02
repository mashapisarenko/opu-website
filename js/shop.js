/* OPU shop: send a GA4 event when an affiliate button is clicked. Harmless if gtag is missing. */
(function () {
  "use strict";
  document.addEventListener("click", function (e) {
    try {
      var a = e.target && e.target.closest ? e.target.closest("a[data-asin]") : null;
      if (!a || typeof window.gtag !== "function") return;
      window.gtag("event", "affiliate_click", {
        category: a.getAttribute("data-category") || "",
        asin: a.getAttribute("data-asin") || ""
      });
    } catch (err) { /* never break the link */ }
  });
})();

/* 2026-11-20: lite YouTube embed. The thumbnail loads first; the player loads only on click (keeps pages fast). */
(function () {
  "use strict";
  document.addEventListener("click", function (e) {
    var a = e.target && e.target.closest ? e.target.closest("a.opu-yt[data-yt]") : null;
    if (!a) return;
    e.preventDefault();
    var f = document.createElement("iframe");
    f.src = "https://www.youtube-nocookie.com/embed/" + a.getAttribute("data-yt") + "?autoplay=1&rel=0";
    f.title = a.getAttribute("aria-label") || "Video";
    f.allow = "accelerometer; autoplay; encrypted-media; picture-in-picture";
    f.allowFullscreen = true;
    a.innerHTML = "";
    a.appendChild(f);
  });
})();

/* 2026-12-01: real Amazon product photos, from the official Creators API only.
   data/amazon_images.json is written by scripts/fetch_amazon_images.py (GitHub Action "Amazon images").
   The image URL the API returned is shown as-is (hotlinked, never re-hosted) inside the existing
   affiliate link, so the click still goes to Amazon with the tag and still fires affiliate_click.
   An entry older than 24 hours is ignored (Associates IP License: an image link may be stored
   up to 24 hours) and the card keeps its drawn illustration. No prices are ever shown. */
(function () {
  "use strict";
  var MAX_AGE_MS = 24 * 3600 * 1000;
  var OK_HOST = /^https:\/\/([a-z0-9-]+\.)*(media-amazon\.com|ssl-images-amazon\.com|images-amazon\.com)\//i;
  if (typeof window.fetch !== "function" || !document.querySelector("a.pimg[data-asin]")) return;

  function apply(map) {
    var now = Date.now();
    var links = document.querySelectorAll("a.pimg[data-asin]");
    for (var i = 0; i < links.length; i++) {
      (function (a) {
        var e = map[a.getAttribute("data-asin")];
        if (!e || typeof e.url !== "string" || !OK_HOST.test(e.url)) return;
        var t = Date.parse(e.fetched_at);
        if (!(now - t < MAX_AGE_MS)) return;
        var old = a.querySelector("img");
        if (!old) return;
        var card = a.closest ? a.closest(".pcard") : null;
        var h = card ? card.querySelector("h3") : null;
        var img = document.createElement("img");
        img.alt = (typeof e.title === "string" && e.title) || (h ? h.textContent : "") || old.alt;
        img.loading = "lazy";
        img.decoding = "async";
        if (e.width > 0 && e.height > 0) { img.width = e.width; img.height = e.height; }
        img.addEventListener("error", function () {
          if (img.parentNode === a) { a.replaceChild(old, img); a.classList.remove("pimg-amz"); }
        });
        img.src = e.url;
        a.replaceChild(img, old);
        a.classList.add("pimg-amz");
      })(links[i]);
    }
  }

  try {
    window.fetch("/data/amazon_images.json", { cache: "no-cache" })
      .then(function (r) { return r.ok ? r.json() : null; })
      .then(function (m) { if (m && typeof m === "object") apply(m); })
      .catch(function () { /* keep the illustrations */ });
  } catch (err) { /* keep the illustrations */ }
})();
