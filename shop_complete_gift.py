# -*- coding: utf-8 -*-
"""The Complete Piano Gift: shop/complete-piano-gift.html (written 2026-12-01).
An instrument + a lesson gift certificate + Alfred's Basic Adult All-in-One Course, Level 1, in three tiers.
Called from make_shop_pages.py (build(globals()) and strip(slug)). Edit here, then rebuild.
Rules: no Amazon prices, no ratings, no sale or discount words, no Amazon images; lesson prices exactly as on
lessons.html; adults learning alone, worldwide; no Las Vegas; no children or parents.
The price line carries the same TODO 2027-01-01 marker as shop_2027.py, so the January 1 task removes it here too."""
import html
import shop_book as BOOK

SLUG = "complete-piano-gift"
TITLE = "The Complete Piano Gift: Piano, Lessons and Method Book"
DESC = ("Give a piano with a plan: an instrument, private online lessons with concert pianist Dr. Maria Pisarenko, "
        "and the method book. Three gift sets.")
H1 = "The complete piano gift: an instrument, a teacher, and the book."
LABEL = "The Complete Piano Gift"
ANSWER = ("A piano without a plan becomes furniture. This gift gives the person all three things a new pianist needs: "
          "an instrument, a teacher and a method book, chosen by a concert pianist, Dr. Maria Pisarenko, DMA.")
TAG = "musicalgalaxi-20"
# Alfred's Basic Adult All-in-One Course, Level 1: the edition the amzn.to/4eZzt2w link on the Alfred page resolves to,
# and the one that gets clicks in the Associates report (2026-12-01). Not in products.json, so it is described here.
ALFRED_ASIN = "B0FG138Q8P"
ALFRED_NAME = "Alfred's Basic Adult All-in-One Course, Level 1"
ALFRED_URL = "https://www.amazon.com/dp/%s?tag=%s" % (ALFRED_ASIN, TAG)
STRIP_SLUGS = {"christmas-gifts-for-pianists", "gifts-for-adult-beginners", "luxury-gifts-for-pianists"}

# (id, name, lead, instrument ASIN, alternative ASIN, alternative line, certificate, why)
SETS = [
 ("concert-gift", "The Concert Gift",
  "For the person who has wanted a real piano for years and is ready to take it seriously.",
  "B0CSMM5M1Z", "B0D15QXV5B", "Kawai DG30 digital grand, if they want the shape of a grand piano in the room",
  ("Ten 60-minute online lessons", "10 &times; 60-minute lessons, $850", "$85 a lesson. Ten full hours: enough to build posture, reading and a first real repertoire."),
  "A concert-quality instrument deserves a concert-quality start. Ten full lessons build the habits that let a fine piano sound like one."),
 ("serious-start", "The Serious Start",
  "For an adult who means it, wants weighted wooden keys, and needs a piano that fits a normal room.",
  "B0CJ5NPG1M", "B08M3P4XL4", "Kawai ES920, another portable piano with a refined touch",
  ("Four 60-minute online lessons", "4 &times; 60-minute lessons, $360", "$90 a lesson. One hour a week for a month: the month that decides whether a new habit lasts."),
  "The first month is where adults either stop or settle in. Four lessons carry them through it, at the instrument they will keep."),
 ("first-step", "The First Step",
  "For a first piano: 88 weighted keys, a sustain pedal in the box, and a small footprint.",
  "B01LY8OUQW", "B07MH391ZF", "Roland FP-10, a compact first piano with a fine touch",
  ("Four 30-minute online lessons", "4 &times; 30-minute lessons, $200", "$50 a lesson. Half an hour a week for a month: a gentle start that still gives every week a next step."),
  "An entry piano and four short lessons are the lowest-risk way to find out that they love it, with someone checking the hands from the first day."),
]

WHY = [
 ("Without a plan, adults stop in the first month.",
  "In my experience, adults who give up on the piano give up early, and not for lack of talent. They sit down, play what they remember, and do not know what to practice tomorrow. A lesson gives every week a next step, and that is what keeps the piano open."),
 ("Posture and hand set-up from day one.",
  "Bench height, a level forearm, a rounded hand and a free wrist. Habits formed alone in the first weeks are the hardest to undo later; I set them right in the first lesson."),
 ("Feedback on recordings is free.",
  "Between lessons, and long after the certificate is used, they can record themselves on a phone and <a href=\"../submit.html\">send me the recording</a>. I listen and write back, at no charge."),
]

FAQS = [
 ("Will the piano arrive before Christmas?",
  "Check the delivery date on Amazon before you buy; it depends on the item, the seller and your address. The lesson gift certificate arrives by email, so that part of the gift is never late."),
 ("Do online lessons work outside the US and in my time zone?",
  "Yes. I teach adults online, worldwide, and we book lessons at a time that suits their time zone. All they need is the instrument and a phone, tablet or laptop with a camera."),
 ("How does the lesson gift certificate arrive?",
  "By email, within 24 hours of the order. You can print it or forward it. The person books the first lesson whenever they are ready; once lessons begin, a ten-lesson package is used within six months and a four-lesson package within two months."),
 ("Do the lessons work with any piano or keyboard?",
  "Yes. Any acoustic piano, digital piano or full-size keyboard works for lessons. I recommend 88 weighted keys, which every instrument in these three sets has, because that is the touch they will keep learning on."),
 ("What is the Alfred book, and why this one?",
  "Alfred's Basic Adult All-in-One Course, Level 1 is a method book written for adults, with lessons, theory and technique in one volume. My free 41-lesson beginner course follows it page by page, so the book, the free videos and the private lessons all work together."),
]


def _e(s): return html.escape(s, quote=False)


def strip(slug):
    """A short link to this page from the gift guides that sell instruments to beginners."""
    if slug not in STRIP_SLUGS: return ""
    return ('<p class="shop-links cg-link" style="margin:18px 0 0"><a class="btn dark" href="%s.html">See the complete piano gift</a> '
            '<span class="muted" style="font-size:.95rem">An instrument, private lessons and the method book, in three gift sets.</span></p>' % SLUG)


def _aff(asin, text, cls="btn shop-btn"):
    return ('<a class="%s" href="https://www.amazon.com/dp/%s?tag=%s" rel="sponsored nofollow noopener" target="_blank" '
            'data-asin="%s" data-category="%s">%s</a>' % (cls, asin, TAG, asin, SLUG, text))


def _cert_card(cid, cert):
    head, line, note = cert
    return ('<article class="pcard"><a class="pimg" tabindex="-1" href="../gift-certificate.html#pricing">'
            '<img src="../images/shop/types/gift-box.svg" width="600" height="450" loading="lazy" decoding="async" alt="Illustration of a gift box: a lesson gift certificate"></a>'
            '<p class="pbadge">The teacher</p><div class="pmeta"><span class="pbrand">Online Piano University</span><span class="ptype">Gift certificate</span></div>'
            '<h3>%s</h3><p><strong>%s.</strong> %s</p>'
            '<p class="pfor"><strong>Taught by</strong> Dr. Maria Pisarenko, DMA, concert pianist and university piano professor, online, worldwide.</p>'
            '<a class="btn shop-btn" href="../gift-certificate.html#pricing">Choose this certificate</a></article>' % (_e(head), line, note))


def _book_card():
    return ('<article class="pcard"><a class="pimg" tabindex="-1" href="%s" rel="sponsored nofollow noopener" target="_blank" data-asin="%s" data-category="%s">'
            '<img src="../images/shop/types/method-book.svg" width="600" height="450" loading="lazy" decoding="async" alt="Illustration of a method book: %s"></a>'
            '<p class="pbadge">The book</p><div class="pmeta"><span class="pbrand">Alfred</span><span class="ptype">Method book</span></div>'
            '<h3>%s</h3><p>A method book written for adults: lessons, theory and technique in one volume. My free 41-lesson course follows it page by page.</p>'
            '<p class="pfor"><strong>It goes with</strong> the <a href="../alfred-adult-all-in-one-book-1.html" style="position:relative;z-index:3">free video lessons for this book</a>.</p>'
            '%s</article>' % (ALFRED_URL, ALFRED_ASIN, SLUG, _e(ALFRED_NAME), _e(ALFRED_NAME), _aff(ALFRED_ASIN, "See the book on Amazon")))


def build(g):
    card, section, faq_html, faq_ld, crumb_ld = (g[k] for k in ("card", "section", "faq_html", "faq_ld", "crumb_ld"))
    pick, related_html, read_next, page, AUTHOR, REPORT, OUT, esc, N = (g[k] for k in ("pick", "related_html", "read_next", "page", "AUTHOR", "REPORT", "OUT", "esc", "N"))
    sets_html, items, idx = "", [], 0
    jump = " ".join('<a class="btn%s" href="#%s">%s</a>' % ("" if k == 0 else " dark", sid, _e(name)) for k, (sid, name, *_r) in enumerate(SETS))
    for n, (sid, name, lead, asin, alt_asin, alt_line, cert, why) in enumerate(SETS, 1):
        p, alt = pick([asin])[0], pick([alt_asin])[0]
        pname = ((N.brand_of(p) + " ") if N.brand_of(p) else "") + N.short_name(p)
        items.append((name + ": " + pname, "https://www.amazon.com/dp/%s?tag=%s" % (asin, TAG)))
        sets_html += ('<div class="tier-head" id="%s"><h3>%d. %s</h3><span>Instrument + lessons + book</span></div>'
                      '<p class="lead" style="margin:0 0 14px">%s</p><div class="pgrid">' % (sid, n, _e(name), _e(lead)))
        sets_html += card(p, idx, SLUG, badge="The instrument"); idx += 1
        sets_html += _cert_card(sid, cert) + _book_card() + "</div>"
        sets_html += ('<div class="howbox" style="margin-top:14px"><p style="margin:0 0 8px"><strong>Why this pairing works.</strong> %s</p>'
                      '<p style="margin:0;font-size:.95rem">Also suits this set: %s %s</p></div>'
                      % (_e(why), _e(alt_line) + ".", _aff(alt_asin, "See it on Amazon", "btn dark")))
    items.append(("Lesson gift certificate: private online lessons with Dr. Maria Pisarenko", "https://onlinepianouniversity.com/gift-certificate.html"))
    items.append(("Method book: " + ALFRED_NAME, ALFRED_URL))
    why = "".join("<li><strong>%s</strong> %s</li>" % (_e(a), b) for a, b in WHY)
    body = section(
        '<div class="howbox quick-answer"><h2>Quick answer</h2><p style="margin:0">The complete piano gift is three things together: a piano with 88 weighted keys, '
        'a gift certificate for private online lessons with me, and Alfred&#39;s Basic Adult All-in-One Course, Level 1, the book my free course follows. '
        'Choose one of the three sets below by how serious the person is and how much room they have.</p></div>'
        '<div class="shop-prose"><p class="lead">A piano without a plan becomes furniture. It happens all the time: a beautiful instrument bought with real hope, '
        'played for two weeks, then left closed. The instrument was never the problem. What was missing was someone to say where the hands go, '
        'what to practice tomorrow and what comes next. This gift gives all three from the start: an instrument, a teacher and the book, '
        'chosen by a concert pianist who teaches adults online, wherever they live.</p></div>' +
        BOOK.card(SLUG) +
        '<p class="shop-links" style="margin:6px 0 0">%s</p>' % jump +
        '<h2 style="margin-top:40px" id="sets">Which complete piano gift should you give?</h2>'
        '<p class="muted">Three sets, from the most generous to the gentlest start. Each one pairs the instrument with lessons and the book. '
        'I list each instrument only by what its Amazon listing says, and I never print an Amazon price: open the listing to see today&#39;s.</p>' +
        sets_html +
        '<section class="shop-cta" id="why-lessons"><h2>Why give lessons with the instrument?</h2><ul class="shop-list">%s</ul>'
        '<p class="shop-links"><a class="btn" href="../gift-certificate.html#pricing">Give a lesson gift certificate</a> '
        '<a class="btn ghost" href="../lessons.html">See private online lessons</a> <a class="btn ghost" href="../free-course.html">&#9654; The free 41-lesson course</a></p>'
        '<p style="margin:0;font-size:.95rem"><!-- TODO 2027-01-01: remove this price line and the same line on the other shop pages (xmas_pair, BANNER_REST in make_shop_pages.py; shop_2027.py) once lesson prices have changed -->'
        'Lesson prices increase January 1, 2027; gift certificates bought by December 31 keep today&#39;s price.</p></section>' % why +
        '<h2 style="margin-top:40px">What do people ask before giving a piano with lessons?</h2><div class="shop-faq">%s</div>' % faq_html(FAQS) +
        read_next(SLUG) +
        '<h2 style="margin-top:40px">What else might you need?</h2>' +
        related_html(["gifts-for-adult-beginners", "christmas-gifts-for-pianists", "luxury-gifts-for-pianists", "which-digital-piano-to-buy", "piano-benches-and-stands", "headphones-for-piano"]) +
        AUTHOR)
    il = {"@context": "https://schema.org", "@type": "ItemList", "name": H1,
          "itemListElement": [{"@type": "ListItem", "position": k + 1, "name": nm, "url": u} for k, (nm, u) in enumerate(items)]}
    lds = [il, faq_ld(FAQS), crumb_ld(LABEL, SLUG)]
    out = page(SLUG, TITLE, DESC, H1, "A gift that gets played", esc(ANSWER), body, lds, '<a href="index.html">Shop</a> / ' + LABEL)
    (OUT / (SLUG + ".html")).write_text(out, encoding="utf-8")
    REPORT.append((SLUG + ".html", TITLE, DESC, len(items)))
