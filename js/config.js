/* ============================================================
   OPU site config — ALL future hookups live here.
   When a product/service comes online, fill in the value below
   and the whole site updates. Nothing else to edit.
   ============================================================ */
window.OPU = {
  // Email provider form endpoint (MailerLite / Beehiiv / Kit).
  // Replace with the real form "action" URL from the provider.
  FORM_ACTION: "https://app.kit.com/forms/9663491/subscriptions", // Kit form "OPU Starter Guide" (connected 2026-07-09)

  // The free course (live now)
  COURSE_URL: "https://www.youtube.com/playlist?list=PLmHakdUcQbtSHDPhBQL8DLmiiKe3CsRzM",
  LESSON1_URL: "https://www.youtube.com/watch?v=AzU01rYWHK8",

  // Future products (placeholders until they ship)
  APP_URL: "",                           // ← Maestra app (future)
  BOOK_URL: "",                          // ← Masha's own method book (future)

  // Student submissions ("Send me your playing")
  SUBMIT_EMAIL: "",                      // ← dedicated address later (falls back to EMAIL)
  SUBMIT_FORM_URL: "",                   // ← hosted upload form (Tally etc., legacy option)
  BACKEND_URL: "https://opu-engine.onrender.com", // OPU Engine (Render, LIVE 2026-07-11) — upload form on submit.html active


  /* ---- CHECKOUT LINKS (fill these in and the whole site goes live) ----
     Paste the Stripe Payment Link (or PayPal link) for each item.
     While a value is empty the button falls back to a pre-filled email,
     so nothing on the site is ever dead or broken. */
  PAY_SINGLE_60:  "",   // <- single 60-minute lesson, $110
  PAY_SINGLE_30:  "",   // <- single 30-minute lesson, $70
  PAY_MONTH_60:   "",   // <- 4 x 60-minute lessons, $380
  PAY_MONTH_30:   "",   // <- 4 x 30-minute lessons, $220
  PAY_PKG_60:     "",   // <- 10 x 60-minute lessons, $900
  PAY_PKG_30:     "",   // <- 10 x 30-minute lessons, $500
  /* Feedback is offered during the pilot - no checkout needed yet.
     When it is time to charge, add PAY_REVIEW / PAY_REVIEW_SUB here
     and put the tier cards back on submit.html. */

  // Contact
  EMAIL: "maria@onlinepianouniversity.com",

  // Social
  YOUTUBE: "https://www.youtube.com/@ONLINEPIANOUNIVERSITY",
  INSTAGRAM: "https://www.instagram.com/online_piano_university/",
  FACEBOOK: "https://www.facebook.com/OnlinePianoUniversity/",
  TIKTOK: "https://www.tiktok.com/@online.piano.university",
  PINTEREST: "https://www.pinterest.com/OnlinePianoUniversity/"
};

/* 2026-12-21: "door" = which part of the site a subscriber or sender came through.
   Used as hidden Kit fields fields[door] / fields[page] and as the GA4 parameter on opu_form_sent. */
window.OPU.doorFor = function (path) {
  path = (path || "/").toLowerCase();
  var file = path.split("/").pop() || "index.html";
  if (path.indexOf("/shop/") === 0) return "shop";
  if (path.indexOf("/christmas/") === 0 || path === "/christmas") return "christmas";
  if (path.indexOf("/blog/") === 0) {
    return /keyboard|digital-piano|gift|bench|pedal|headphones|metronome|best-/.test(file) ? "blog-gear" : "blog-learning";
  }
  if (file === "submit.html" || file === "contact.html") return "feedback";
  if (file === "index.html" || file === "free-course.html" || file === "start.html" || file === "first-piece.html" ||
      file === "lessons.html" || file.indexOf("piano-lessons-") === 0) return "course";
  return "other";
};
window.OPU.door = function () { return window.OPU.doorFor(location.pathname); };
