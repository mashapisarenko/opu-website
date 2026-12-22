
/* ---- OPU contact + recording form (rendered into every <div data-opu-form>) ---- */
(function () {
  var holders = document.querySelectorAll("[data-opu-form]");
  if (!holders.length) return;
  // 2026-12-22: on most pages this file loads BEFORE js/config.js (both deferred), so the engine
  // address must be read again once every script has run; reading it only here left it empty
  // and "Send" fell back to the visitor's mail app, dropping any attached recording.
  var backend = "";
  function readBackend() { backend = ((window.OPU && window.OPU.BACKEND_URL) || "").replace(/\/$/, ""); return backend; }
  readBackend();
  var MAIL = "maria@onlinepianouniversity.com";
  function wake() { if (readBackend()) { try { fetch(backend + "/health", { mode: "cors" }).catch(function () {}); } catch (e) {} } } // wake the engine
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", wake); else wake();

  var lessons = "";
  for (var i = 1; i <= 41; i++) lessons += '<option value="' + i + '">Lesson ' + i + "</option>";

  holders.forEach(function (h, n) {
    var p = "of" + n + "-";
    var optPhone = h.getAttribute("data-phone") === "optional";
    h.innerHTML =
      '<form class="ofrm" novalidate>' +
      '<div class="ofrow"><div><label for="' + p + 'name">Your name</label><input id="' + p + 'name" name="name" autocomplete="name"></div>' +
      '<div><label for="' + p + 'email">Email *</label><input id="' + p + 'email" name="email" type="email" autocomplete="email" required></div></div>' +
      '<div class="ofrow"><div><label for="' + p + 'phone">Phone' + (optPhone ? ' <span>(optional)</span>' : ' *') + '</label><input id="' + p + 'phone" name="phone" type="tel" autocomplete="tel"' + (optPhone ? '' : ' required') + '></div>' +
      '<div><label for="' + p + 'found">How did you find us? *</label><select id="' + p + 'found" name="found_via" required><option value="">Choose one</option>' +
      '<option value="youtube">YouTube</option><option value="google">Google or another search engine</option><option value="instagram">Instagram</option>' +
      '<option value="facebook">Facebook</option><option value="tiktok">TikTok</option><option value="pinterest">Pinterest</option>' +
      '<option value="blog">An article on this site</option><option value="friend">A friend or a recommendation</option>' +
      '<option value="concert">A concert, or mariapisarenko.com</option><option value="other">Somewhere else</option></select></div></div>' +
      '<div class="ofrow"><div><label for="' + p + 'need">What can I help with?</label><select id="' + p + 'need" name="need">' +
      '<option value="feedback">Written feedback on a course lesson (1-41)</option><option value="lessons">Private 1-on-1 lessons on Zoom</option><option value="gift">Gift certificate</option>' +
      '<option value="returning">I played as a child and want to come back</option><option value="course">A question about the free video course</option>' +
      '<option value="book">A question about a book</option><option value="press">Press, concerts or collaboration</option><option value="other">Something else</option></select></div>' +
      '<div><label for="' + p + 'where">Where exactly? <span>(optional)</span></label><input id="' + p + 'where" name="found_other" placeholder="e.g. the video on middle C"></div></div>' +
      '<label for="' + p + 'msg">Your message</label><textarea id="' + p + 'msg" name="message" placeholder="What would you like to play, and what feels hard?"></textarea>' +
      '<div class="ofrec"><label for="' + p + 'file"><b>Attach a recording of your playing</b> <span>(optional; audio alone is enough)</span></label>' +
      '<p class="muted" style="margin:0 0 6px;font-size:.9rem">Feedback is only for recordings of lessons 1&ndash;41 of my free course (Alfred&#39;s Basic Adult All-in-One Course, Level 1), not other pieces.</p>' +
      '<input id="' + p + 'file" type="file" name="file" accept="audio/*,video/*,.m4a,.mp3,.wav,.mp4,.mov">' +
      '<div class="ofrecmore" style="display:none"><label for="' + p + 'lesson">Which lesson did you play?</label><select id="' + p + 'lesson" name="lesson"><option value="">Choose a lesson</option>' + lessons + '</select>' +
      '<label class="ofchk"><input type="checkbox" name="consent" value="on"> I am sending this recording so Dr. Pisarenko can give me written feedback by email.</label></div></div>' +
      '<div class="ofhp" aria-hidden="true"><label>Leave this empty<input name="website" tabindex="-1" autocomplete="off"></label></div>' +
      '<div class="ofact"><button class="btn" type="submit">Send</button><span class="ofalt">Or email <a href="mailto:' + MAIL + '">' + MAIL + '</a></span></div>' +
      '<p class="ofmsg ok" style="display:none">Thank you. It is on its way to me, and I read and answer every one myself. Feedback on a recording arrives by email. What is free: the 41-lesson video course and written feedback. Private Zoom lessons are paid.</p>' +
      '<p class="ofmsg err" style="display:none"></p></form>';

    var f = h.querySelector("form"), file = f.querySelector('input[type="file"]'), more = f.querySelector(".ofrecmore");
    var ok = f.querySelector(".ofmsg.ok"), err = f.querySelector(".ofmsg.err"), btn = f.querySelector("button");
    file.addEventListener("change", function () { more.style.display = file.files.length ? "block" : "none"; });
    function v(name) { var e = f.elements[name]; return e ? (e.value || "").trim() : ""; }
    function mailto() {
      var body = "Name: " + v("name") + "\nPhone: " + v("phone") + "\nHow I found you: " + v("found_via") + "\n\n" + v("message");
      return "mailto:" + MAIL + "?subject=" + encodeURIComponent("Website message") + "&body=" + encodeURIComponent(body);
    }
    function post(path, fd) {
      return fetch(backend + path, { method: "POST", body: fd }).then(function (r) { return r.json(); });
    }
    f.addEventListener("submit", function (ev) {
      ev.preventDefault(); err.style.display = "none";
      if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(v("email"))) { err.textContent = "Please enter your email so I can reply."; err.style.display = "block"; return; }
      if (!(h.getAttribute("data-phone") === "optional" && !v("phone")) && v("phone").replace(/\D/g, "").length < 7) { err.textContent = "Please enter your phone number."; err.style.display = "block"; return; }
      if (!v("found_via")) { err.textContent = "Please tell me how you found us."; err.style.display = "block"; return; }
      var hasFile = file.files.length > 0;
      if (hasFile && (!v("lesson") || !f.elements.consent.checked)) { err.textContent = "For a recording, please choose the lesson and tick the box."; err.style.display = "block"; return; }
      if (!readBackend()) { window.location.href = mailto(); return; }
      btn.disabled = true; btn.textContent = "Sending...";
      var fd = new FormData();
      ["name", "email", "found_via", "found_other", "need", "message", "website"].forEach(function (k) { fd.append(k, v(k)); });
      fd.append("phone", v("phone"));
      var jobs = [post("/contact", fd)];
      if (hasFile) {
        var sd = new FormData();
        sd.append("email", v("email")); sd.append("lesson", v("lesson")); sd.append("consent", "on");
        sd.append("note", v("message").slice(0, 500)); sd.append("file", file.files[0]);
        jobs.push(post("/submit", sd));
      }
      Promise.all(jobs).then(function (res) {
        var bad = res.filter(function (d) { return !(d && d.ok); })[0];
        if (bad) throw new Error(bad.error || "failed");
        f.querySelectorAll("input,select,textarea,button").forEach(function (x) { x.disabled = true; });
        btn.textContent = "Sent \u2713";
        ok.style.display = "block";
        if (window.gtag) gtag("event", "opu_form_sent", { found_via: v("found_via"), recording: hasFile ? 1 : 0, door: (window.OPU && window.OPU.door) ? window.OPU.door() : "other" });
      }).catch(function (e) {
        btn.disabled = false; btn.textContent = "Send";
        err.innerHTML = (e && e.message && e.message !== "failed" && e.message !== "Failed to fetch" ? e.message + " " : "The form could not send just now. ") +
          '<a href="' + mailto() + '">Send the same message by email</a>.';
        err.style.display = "block";
      });
    });
  });

  // top band toggle
  document.querySelectorAll("[data-opu-toggle]").forEach(function (b) {
    b.addEventListener("click", function () {
      var panel = document.querySelector(".contactpanel"); if (!panel) return;
      var open = panel.style.display === "block"; panel.style.display = open ? "none" : "block";
      b.setAttribute("aria-expanded", open ? "false" : "true");
    });
  });
})();

/* 2026-12-03: count every Amazon click on every page (blog, books, gift guides), not only shop buttons.
   Shop buttons (a[data-asin]) are already counted by js/shop.js, so they are skipped here. */
(function () {
  "use strict";
  document.addEventListener("click", function (e) {
    try {
      var a = e.target && e.target.closest ? e.target.closest("a[href]") : null;
      if (!a || a.hasAttribute("data-asin") || typeof window.gtag !== "function") return;
      var href = a.href || "";
      if (!/(^|\.)amazon\.[a-z.]+\/|amzn\.to\//i.test(href)) return;
      var m = href.match(/\/(?:dp|gp\/product)\/([A-Z0-9]{10})/i);
      window.gtag("event", "affiliate_click", {
        category: "article",
        asin: m ? m[1].toUpperCase() : (/amzn\.to/i.test(href) ? "short-link" : ""),
        link_url: href.slice(0, 100)
      });
    } catch (err) { /* never break the link */ }
  });
})();

/* 2026-12-21: count every click on a link to YouTube (course playlist, lessons, channel) so the site can see how many visitors it sends there. */
(function () {
  "use strict";
  document.addEventListener("click", function (e) {
    try {
      var a = e.target && e.target.closest ? e.target.closest("a[href]") : null;
      if (!a || typeof window.gtag !== "function") return;
      var host = (a.hostname || "").toLowerCase();
      if (!/(^|\.)youtube\.com$|(^|\.)youtu\.be$/.test(host)) return;
      window.gtag("event", "youtube_click", {
        link_url: (a.href || "").slice(0, 100),
        page_path: location.pathname
      });
    } catch (err) { /* never break the link */ }
  });
})();
