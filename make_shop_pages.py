# -*- coding: utf-8 -*-
"""Builds the affiliate shop: shop/*.html, from _shop/products.json (outside the repo).

Run from opu-website/:  python3 make_shop_pages.py [path/to/products.json]
Rules baked in: no prices, no ratings or review counts, no Amazon images (cards use our own
type illustrations from images/shop/types/, mapped in shop_illus.py); every link is
https://www.amazon.com/dp/{ASIN}?tag=opusite-20 with rel="sponsored nofollow noopener".
price_usd_seen is used only to bucket gift guides, and is never printed.

2026-11-10: SEO + store layer (shop_seo.py) - answer-first hero lines, buyer-question H2s,
new pages (accessories, metronomes, music stands, music lovers, Christmas + Hanukkah, stocking
stuffers), shop-by-need / shop-by-budget / holiday rows on the hub, department nav, a "who it's
for" line on every card, read-next links, and the international note behind ONELINK_ACTIVE.
"""
import json, html, re, sys, pathlib, importlib.util, collections

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "blog"))
import _eeat  # E-E-A-T box and Person JSON-LD, shared with the blog (2026-11-20)
import shop_content as C, shop_notes as N, shop_depth as D, shop_illus as SI
from shop_text import ARTICLE, GUIDES, HUB
import shop_seo as S

SITE = "https://onlinepianouniversity.com"
TAG = "opusite-20"
DISC = ("As an Amazon Associate I earn from qualifying purchases. Some links on this page are affiliate links; "
        "buying through them costs you nothing extra.")
TIERS = [("budget", "Budget picks"), ("mid", "Mid-range picks"), ("premium", "Premium picks"), ("luxury", "Luxury picks")]
TIER_LABEL = dict(TIERS)
ILLUS_NOTE = "Illustrations show the type of product; see the exact item and its photos on Amazon."
OUT = HERE / "shop"
PRODUCTS = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent / "_shop" / "products.json"

# International buyers. Amazon OneLink is NOT active on the opusite-20 account yet, so the
# visible line only says the links go to Amazon.com. Once OneLink is live, set this to True and
# regenerate: the OneLink sentence replaces the visible line on every shop page.
ONELINK_ACTIVE = True
INTL_VISIBLE = "Links go to Amazon.com; Amazon ships many items internationally."
INTL_ONELINK = "Shopping from the UK, Canada, Australia or Europe? Amazon links open your local Amazon store when available."

def intl_note():
    if ONELINK_ACTIVE:
        return '<p class="intl-note">%s</p>' % INTL_ONELINK
    return ('<!-- ONELINK placeholder (switch on with ONELINK_ACTIVE = True in make_shop_pages.py): %s -->'
            '<p class="intl-note">%s</p>' % (INTL_ONELINK, INTL_VISIBLE))

TPL = (HERE / "blog" / "russian-school-vs-american-piano-method.html").read_text(encoding="utf-8")
spec = importlib.util.spec_from_file_location("cb", HERE / "blog" / "_contact_blocks.py")
cb = importlib.util.module_from_spec(spec); spec.loader.exec_module(cb)
BLOCKS = cb._blocks()

def esc(s): return html.escape(s, quote=False)
def attr(s): return html.escape(s, quote=True)
def jd(o): return json.dumps(o, ensure_ascii=False).replace("</", "<\\/")

HEAD_PRE = TPL[:TPL.index("<title>")]
HEAD_MID = TPL[TPL.index('<link rel="manifest"'):TPL.index('<script type="application/ld+json">')]
HEAD_MID = HEAD_MID.replace('<link rel="stylesheet" href="../css/site.css">',
                            '<link rel="stylesheet" href="../css/site.css">\n<link rel="stylesheet" href="../css/shop.css">')
HEADER = TPL[TPL.index('<header class="site">'):TPL.index("</header>") + 9]
HEADER = HEADER.replace('<a href="../shop/index.html">Shop</a>', '<a href="../shop/index.html" class="active">Shop</a>')
HEADER = HEADER.replace('<a href="index.html">Blog</a>', '<a href="../blog/index.html">Blog</a>')
FOOTER = TPL[TPL.index('<footer id="footer">'):TPL.index("</footer>") + 9]
FOOTER = FOOTER.replace('<a href="index.html">Blog</a>', '<a href="../blog/index.html">Blog</a>')
FOOTER = re.sub(r'<p class="disclaimer"[^>]*>As an Amazon Associate I earn from qualifying purchases\.</p>',
                '<p class="shop-disc-foot">As an Amazon Associate I earn from qualifying purchases.</p>', FOOTER)
AUTHOR = ('<aside class="card" style="display:flex;gap:16px;align-items:center;margin:34px 0 0;padding:18px 20px">'
          '<img src="../images/blog/dr-maria-pisarenko-piano-concert-gown.jpg" alt="Dr. Maria Pisarenko, concert pianist" width="96" height="96" style="width:96px;height:96px;border-radius:50%;object-fit:cover" loading="lazy">'
          '<p style="margin:0"><strong>Dr. Maria Pisarenko, D.M.A.</strong> is a concert pianist who has taught piano at universities in the USA. She teaches adults online at Online Piano University and chooses everything in this shop herself.</p></aside>')
CAPTURE = re.search(r'<section class="section" style="padding-top:0">\s*<div class="wrap">\s*<div class="capture">.*?</section>', TPL, re.S).group(0)
SCRIPTS = '<script src="../js/config.js" defer></script>\n<script src="../js/site.js" defer></script>\n<script src="../js/shop.js" defer></script>'

def load():
    data = json.loads(PRODUCTS.read_text(encoding="utf-8"))
    return data
DATA = load()
BY_ASIN = {}
for p in DATA:
    BY_ASIN.setdefault(p["asin"], p)

S.apply(C.PAGES, GUIDES, HUB, ARTICLE, D)
import shop_pianos as P
P.apply(C, GUIDES, HUB, ARTICLE, D, S, N, P.NEW_ARTICLES)
for _k, _v in P.BLOG_MORE.items():
    S.BLOG[_k] = list(S.BLOG.get(_k, [])) + [b for b in _v if b not in S.BLOG.get(_k, [])]
P.ARTICLE_PATCH(ARTICLE)
import shop_tech as TECH
TECH.apply(C, GUIDES, HUB, ARTICLE, D, S, N, SI)
import shop_striking as ST  # 2026-11-20 striking-distance layer
ST.apply(C.PAGES, GUIDES)
import shop_2027 as Y27  # 2026-11-20 New Year 2027 landing page
S.BLOG[Y27.SLUG] = list(Y27.LINKED_ARTICLES)
import shop_complete_gift as CG  # 2026-12-01 instrument + lessons + method book page
import shop_book as BOOK  # 2026-12-05 her own Christmas book card on the gift guides

def url(p): return "https://www.amazon.com/dp/%s?tag=%s" % (p["asin"], TAG)

SEEN_FOR = set()
PAGE_TEXT = {}

def _who_unique(p, full):
    w = S.who_for(p)
    if w in SEEN_FOR:
        w = w.rstrip(".") + "; this one is the %s." % full
    SEEN_FOR.add(w)
    return w

def _texts(p, i, group, full):
    k = p["asin"]
    if k not in PAGE_TEXT:
        PAGE_TEXT[k] = (N.note(p, i, group), _who_unique(p, full))
    return PAGE_TEXT[k]

def card(p, i, cat, group=None, tier_tag=True, badge=None):
    """Product card: our own type illustration on top (never an Amazon photo), the whole card clickable,
    the listing-based note, and a "who it's for" line."""
    b = N.brand_of(p)
    name = N.short_name(p)
    ty, label = SI.type_of(p)
    full = ((b + " ") if b else "") + name
    link = 'href="%s" rel="sponsored nofollow noopener" target="_blank" data-asin="%s" data-category="%s"' % (url(p), p["asin"], attr(cat))
    meta = '<span class="pbrand">%s</span>' % (esc(b) if b else "Online Piano University pick")
    meta += '<span class="ptype">%s</span>' % esc(label)
    img = ('<a class="pimg" tabindex="-1" %s><img src="../images/shop/types/%s.svg" width="600" height="450" loading="lazy" decoding="async" alt="%s"></a>'
           % (link, ty, attr(SI.alt_text(label, full))))
    flag = ('<p class="pbadge">%s</p>' % esc(badge)) if badge else ""
    return ('<article class="pcard%s">%s%s<div class="pmeta">%s</div><h3>%s</h3><p>%s</p>'
            '<p class="pfor"><strong>I suggest it for</strong> %s</p>'
            '<a class="btn shop-btn" %s>See it on Amazon</a></article>'
            % (" pcard-top" if badge else "", img, flag, meta, esc(name), esc(_texts(p, i, group, full)[0]), esc(_texts(p, i, group, full)[1]), link))

def item_list_ld(products, name):
    return {"@context": "https://schema.org", "@type": "ItemList", "name": name,
            "itemListElement": [{"@type": "ListItem", "position": k + 1,
                                 "name": ((N.brand_of(p) + " ") if N.brand_of(p) else "") + N.short_name(p),
                                 "url": url(p)} for k, p in enumerate(products)]}

def crumb_ld(label, slug):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Online Piano University", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Shop", "item": SITE + "/shop/"},
        {"@type": "ListItem", "position": 3, "name": label, "item": SITE + "/shop/" + slug + ".html"}]}

def with_intl(faqs):
    faqs = list(faqs)
    if not any(q.startswith("Shopping outside the US") for q, a in faqs):
        faqs.append(P.INTL_FAQ)
    return faqs

def faq_ld(faqs):
    faqs = with_intl(faqs)
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}

def faq_html(faqs):
    faqs = with_intl(faqs)
    return "".join("<details><summary>%s</summary><p>%s</p></details>" % (esc(q), esc(a)) for q, a in faqs)

def related_html(slugs):
    names = {pg["slug"]: (pg["icon"], pg["label"], pg["blurb"]) for pg in C.PAGES}
    names.update({k: (v.get("icon", "🎁"), v["label"], v["blurb"]) for k, v in GUIDES.items()})
    names["pianos"] = ("🎹", "Pianos Department", "Every kind of piano, budget to luxury.")
    names["which-digital-piano-to-buy"] = ("🎹", "Which Digital Piano to Buy", "A long guide for adult beginners.")
    cards = "".join('<a class="catcard" href="%s.html"><div class="ico">%s</div><h3>%s</h3><p>%s</p></a>' %
                    (s, names[s][0], esc(names[s][1]), esc(names[s][2])) for s in slugs)
    return '<div class="catgrid">%s</div>' % cards

def blog_item(b):
    live = (HERE / "blog" / (b + ".html")).exists()
    queued = (HERE / "blog" / "_queue" / (b + ".html")).exists()
    if b not in S.BLOG_TITLES:
        m = re.search(r"<h1[^>]*>(.*?)</h1>", (HERE / "blog" / (b + ".html") if live else HERE / "blog" / "_queue" / (b + ".html")).read_text(encoding="utf-8"), re.S)
        S.BLOG_TITLES[b] = html.unescape(re.sub(r"<[^>]+>", "", m.group(1)).strip())
    title = esc(S.BLOG_TITLES[b])
    if live or not queued:
        return '<li><a href="../blog/%s.html">%s</a></li>' % (b, title)
    # parked until the article is published (blog/_pending_links.py restores the link on the day)
    return '<li><span data-link-pending="%s" data-shop="1">%s</span></li>' % (b, title)

def read_next(slug):
    items = "".join(blog_item(b) for b in S.BLOG.get(slug, []))
    items += ('<li><a href="../gift-certificate.html">Give online piano lessons as a gift</a></li>'
              '<li><a href="../lessons.html">Private online piano lessons with me</a></li>')
    return '<h2 style="margin-top:40px">Where should you read next?</h2><ul class="readnext">%s</ul>' % items


# ---------------------------------------------------------------- conversion layer (2026-11-14)
PIANO_SLUGS = {"pianos", "digital-pianos", "home-digital-pianos", "hybrid-and-digital-grand-pianos", "stage-pianos", "keyboards",
               "which-digital-piano-to-buy"}
PAIR_PIANO = [("piano-benches-and-stands", "A bench or keyboard stand", "Sit at the right height; a stand that does not wobble."),
              ("headphones-for-piano", "Headphones", "Practice at any hour without disturbing anyone."),
              ("piano-pedals", "A sustain pedal", "Piano-style pedals that stay put."),
              ("keyboard-cases-and-covers", "A case or cover", "Carry it, or keep dust off it."),
              ("piano-accessories", "Every accessory", "The short list of what a digital piano really needs.")]
PAIR_GEAR = [("pianos", "All pianos", "Digital, wooden-key, stage and digital grand, budget to luxury."),
             ("digital-pianos", "Portable digital pianos", "88 weighted keys that fit a small room."),
             ("home-digital-pianos", "Home digital pianos", "Cabinet pianos with their own stand and pedals."),
             ("which-digital-piano-to-buy", "Which digital piano to buy", "My long guide for adult beginners.")]
GEAR_SLUGS = {"piano-benches-and-stands", "headphones-for-piano", "piano-pedals", "keyboard-cases-and-covers", "piano-accessories",
              "speakers-for-keyboards", "stand-lights", "music-stands", "metronomes-and-tuners", "piano-care", "record-yourself-playing",
              "microphones-and-audio-interfaces", "practice-tools"} | set(TECH.TECH_SLUGS)

def pair_strip(slug):
    """Links between related shop categories: a piano page points to bench, headphones, pedal, stand/case; gear pages point back to pianos."""
    if slug in PIANO_SLUGS:
        title, items = "Which gear goes with the piano?", PAIR_PIANO
    elif slug in GEAR_SLUGS:
        title, items = "Still choosing the piano itself?", PAIR_GEAR
    else:
        return ""
    chips = "".join('<a class="paircard" href="%s.html"><strong>%s</strong><span>%s</span></a>' % (s_, esc(t), esc(b))
                    for s_, t, b in items if s_ != slug)
    return '<div class="pairstrip"><h2>%s</h2><div class="pairgrid">%s</div></div>' % (title, chips)

def guide_callout(slug):
    """Every shop page points to its best guide article, near the top."""
    arts = S.BLOG.get(slug, [])
    if not arts: return ""
    return ('<div class="bestguide"><strong>Read first</strong><ul>%s</ul>'
            '<span>My guide on this, written for adults learning alone.</span></div>' % blog_item(arts[0]))

def cross_sell(slug):
    """On piano and keyboard pages: the free course, the gift certificate and the upcoming method book series."""
    if slug not in PIANO_SLUGS: return ""
    return ('<section class="shop-cta cross"><h2>Got the piano? Start with the free course</h2>'
            '<p>An instrument is only the beginning. My 41-lesson beginner course is free and I read the playing you send me. '
            'I am also preparing a method book series for adults who learn alone; the email list on this page hears first.</p>'
            '<p class="shop-links"><a class="btn" href="../free-course.html">&#9654; Start the free course</a> '
            '<a class="btn ghost" href="../gift-certificate.html">Give online piano lessons as a gift</a></p></section>')

def _score(p):
    return (p.get("rating") or 0) * min(1.0, (p.get("rating_count") or 0) / 300.0) + (0.01 if p.get("in_stock") else 0)

def top3(prods):
    """Best overall / best value / premium, from tiers. Rating data is internal and only breaks ties; it is never printed."""
    by = collections.defaultdict(list)
    for p in prods: by[p["tier"]].append(p)
    best = lambda ps: max(ps, key=_score) if ps else None
    overall = best(by["mid"]) or best(by["premium"]) or best(by["budget"]) or best(prods)
    value = best([p for p in by["budget"] if p is not overall]) or best([p for p in by["mid"] if p is not overall])
    prem = best(by["premium"] + by["luxury"])
    out = []
    for lab, p in (("Best overall", overall), ("Best value", value), ("Premium pick", prem)):
        if p is not None and all(p is not q for _, q in out): out.append((lab, p))
    return out

def top3_html(prods, cat, labelled=None):
    picks = labelled if labelled is not None else top3(prods)
    if len(picks) < 2: return ""
    cards = "".join(card(p, k, cat, badge=lab) for k, (lab, p) in enumerate(picks))
    return ('<div class="top3"><h2>My top %d picks, before the long list</h2>'
            '<p class="muted">If you only read one section, read this: one pick for most people, one for a careful budget, one to grow into.</p>'
            '<div class="pgrid">%s</div></div>' % (len(picks), cards))

# ---------------------------------------------------------------- Christmas conversion layer (2026-11-20)
XMAS_SLUGS = {"index": "A keyboard, a piano, headphones or a microphone is a gift that gets used every day for years.",
              "pianos": "A piano is the gift that gets played every day, long after the wrapping is gone.",
              "digital-pianos": "A weighted-key digital piano is the gift I would give an adult who has always wanted to play.",
              "keyboards": "A keyboard is the easiest way to give someone a first year of music without a big space or a big spend.",
              "headphones-for-piano": "Headphones let a new pianist practice at any hour, which is often what decides whether they keep playing.",
              "microphones-and-audio-interfaces": "A microphone or interface lets a player record their own playing and hear it back, the fastest way to improve.",
              "gifts-for-pianists": "Every pick on this page is something I would give a pianist, chosen for how it will actually be used."}
XMAS_GUIDES = [("christmas-gifts-for-pianists", "Christmas gifts for pianists"), ("gifts-for-pianists", "Gifts for pianists"),
               ("gifts-for-adult-beginners", "Gifts for adult beginners"), ("luxury-gifts-for-pianists", "Luxury gifts for pianists")]

def xmas_lead(slug):
    """Warm Christmas lead, links to the gift guides, and the plain order-early reminder. Only on the shop index and the six biggest departments."""
    if slug not in XMAS_SLUGS: return ""
    links = " ".join('<a class="btn dark" href="%s.html">%s</a>' % (s_, esc(t)) for s_, t in XMAS_GUIDES if s_ != slug)
    return ('<div class="howbox xmas-lead"><h2><span aria-hidden="true">🎄</span> Christmas gift ideas, chosen by a concert pianist</h2>'
            '<p style="margin:0 0 10px">%s My Christmas gift guides collect what I would give a pianist or a new learner.</p>'
            '<p class="shop-links" style="margin:0 0 12px">%s</p>'
            '<p class="xmas-order" style="margin:0"><strong>Order early for Christmas delivery.</strong> Check the delivery date on Amazon before you buy; it depends on the item, the seller and your address.</p></div>'
            % (esc(XMAS_SLUGS[slug]), links))

def xmas_pair(slug):
    """Gift a keyboard together with a gift certificate for first lessons."""
    if slug not in XMAS_SLUGS: return ""
    return ('<section class="shop-cta xmas-pair"><h2>Give lessons with the keyboard</h2>'
            '<p>The gift that works best is the instrument plus someone to learn from. Give the keyboard, and add a gift certificate for first lessons with me, '
            'Dr. Maria Pisarenko, a concert pianist who teaches adults online, wherever they live.</p>'
            '<p class="shop-links"><a class="btn" href="../gift-certificate.html">Give a lesson gift certificate</a> '
            '<a class="btn ghost" href="../lessons.html">See private online lessons</a></p>'
            '</section>')

def head_block(slug, top):
    return xmas_lead(slug) + BOOK.first(slug) + top + BOOK.strip(slug) + xmas_pair(slug) + CG.strip(slug) + Y27.strip(slug) + guide_callout(slug) + pair_strip(slug) + cross_sell(slug)

OPU_PATH = """<section class="shop-cta"><h2>Would you rather learn than buy more gear?</h2>
<p>The shop exists to support your learning. The learning itself can start free: all 41 lessons of my beginner course are published, and I give feedback on your playing. When you want a teacher, I take private students online. I am also preparing a method book series for adults who learn alone.</p>
<p class="shop-links"><a class="btn" href="../free-course.html">&#9654; Start the free 41-lesson course</a> <a class="btn ghost" href="../lessons.html">Private online lessons</a> <a class="btn ghost" href="../submit.html">Send me your playing for feedback &rarr;</a> <a class="btn ghost" href="../gift-certificate.html">Give online piano lessons</a></p></section>"""

GIFT_CARD = ('<a class="giftcard" href="../gift-certificate.html"><div class="gc-art" aria-hidden="true">🎁</div><div>'
             '<span class="gc-eyebrow">Featured gift</span><h3>Gift online piano lessons</h3>'
             '<p>Private online lessons with me, Dr. Maria Pisarenko, D.M.A., concert pianist and piano teacher. A gift certificate suits an adult beginner, '
             'a returning player, or a parent who always wanted to learn, wherever they live.</p>'
             '<span class="btn">Give online lessons &rarr;</span></div></a>')

BANNER_LEAD = "Black Friday at Online Piano University"  # change to "Holiday gifts at Online Piano University" later
BANNER_REST = "gift certificates for online piano lessons."
BANNER = ""  # Black Friday banner removed 2026-12-21 (offer ended)

# department nav shown under the banner on every shop page
NAV = [("index", "Shop home"), ("pianos", "Pianos"), ("digital-pianos", "Digital pianos"), ("home-digital-pianos", "Home pianos"),
       ("hybrid-and-digital-grand-pianos", "Grand & wooden-key"), ("stage-pianos", "Stage pianos"), ("keyboards", "Keyboards"), ("piano-accessories", "Accessories"),
       ("headphones-for-piano", "Headphones"), ("microphones-and-audio-interfaces", "Microphones"), ("keyboard-cases-and-covers", "Cases"), ("piano-benches-and-stands", "Benches"), ("piano-pedals", "Pedals"),
       ("music-stands", "Music stands"), ("metronomes-and-tuners", "Metronomes"), ("stand-lights", "Piano lamps"),
       ("piano-books-and-sheet-music", "Books"),
       ("audio-interfaces-for-home-recording", "Interfaces"), ("studio-monitors-for-home-recording", "Studio monitors"), ("midi-keyboard-controllers", "MIDI keyboards"), ("ipad-music-stands-and-page-turners", "Tablet stands"), ("record-yourself-playing", "Recording"), ("music-home-decor", "Decor"),
       ("gifts-for-pianists", "Gifts"), ("christmas-gifts-for-pianists", "Christmas"), ("complete-piano-gift", "Complete gift"), ("start-piano-in-2027", "Start in 2027")]

def shop_nav(slug):
    lis = "".join('<li><a href="%s.html"%s>%s</a></li>' % (s, ' aria-current="page"' if s == slug else "", esc(t)) for s, t in NAV)
    return '<nav class="shop-nav" aria-label="Shop departments"><div class="wrap"><ul>%s</ul></div></nav>' % lis

# ---- 2026-11-20 SEO layer: freshness, one lite video per big department, page-level author schema ----
UPDATED_ISO = "2026-11-20"
FRESH = {  # gift/guide pages: "2026" in the title (<= 60 chars, unique) and a visible Updated line
    "gifts-for-pianists": "Gifts for Pianists 2026: Piano Gifts by Budget",
    "christmas-gifts-for-pianists": "Christmas Gifts for Pianists 2026 | Plus Hanukkah Ideas",
    "gifts-for-adult-beginners": "Gifts for Adult Piano Beginners 2026: What They Need",
    "luxury-gifts-for-pianists": "Luxury Gifts for Pianists 2026 and Music Lovers",
    "stocking-stuffers-for-musicians": "Stocking Stuffers for Musicians and Pianists 2026",
    "gifts-for-music-lovers": "Gifts for Music Lovers 2026: Music Gifts for Adults",
    "gifts-for-piano-teachers": "Piano Teacher Gifts 2026: Music Teacher Gift Ideas",
    "which-digital-piano-to-buy": "Which Digital Piano to Buy in 2026: Adult Beginner Guide",
    "start-piano-in-2027": "Start Piano in 2027: The Keyboard and Lessons You Need",
}
# Only videos already published on this site (alfred-adult-all-in-one-book-1.html, about.html, sitemap-video.xml).
VIDEOS = {
    "pianos": ("AzU01rYWHK8", "Warm-Up, Posture & Finding the Keys: Adult Beginner Piano Lesson 1",
               "Warm up your hands, sit with correct posture, curve your fingers, number your fingers, read the black-key groups and find every white key (A-G).",
               "2026-07-06", "PT21M36S", "Before you choose a piano, watch how I teach sitting and finding the keys: this is what any instrument has to support."),
    "digital-pianos": ("7hBX4TPSqUs", "The D7 Chord & How to Use the Damper (Sustain) Pedal",
               "The D7 chord and its inversions, the G and D7 chords as block and broken chords, and correct damper-pedal technique.",
               "2026-07-06", "PT21M2S", "A digital piano needs a real sustain pedal. Here is how I teach the damper pedal in my free course."),
    "keyboards": ("3FZpHl5RXjc", "Middle C Position on Piano: Where to Put Both Hands",
               "Setting your left hand (finger 5 on F) and right hand (thumb on middle C) around middle C, with a warm-up in the new position.",
               "2026-07-06", "PT4M26S", "On any keyboard, a beginner finds the hands the same way. A short lesson from my free course."),
    "headphones-for-piano": ("OjTvSTq52b0", "Crescendo & Diminuendo on Piano: Dynamics for Adult Beginners",
               "Reviewing p, mf and f, then crescendo and diminuendo, shaping a phrase, and a song in 3/4 in Middle C Position.",
               "2026-07-06", "PT7M53S", "Good headphones let you hear soft and loud. Here is how I teach dynamics, the thing headphones help you listen for."),
    "microphones-and-audio-interfaces": ("rQi6kZEEu2U", "Solo Piano Recital, Southern Utah University - Dr. Maria Pisarenko",
               "A full solo piano recital by concert pianist Dr. Maria Pisarenko, DMA, at Southern Utah University.",
               "2026-08-26", None, "A recital recording of mine: the sound you are trying to capture when you record a piano at home."),
    "gifts-for-pianists": ("3ZXkzkgqb2Y", "Grieg: Piano Concerto in A minor, live with orchestra - Dr. Maria Pisarenko",
               "Concert pianist Dr. Maria Pisarenko, DMA, performs Grieg's Piano Concerto in A minor live with orchestra.",
               "2026-08-26", None, "The pianist behind these gift picks, playing Grieg's Piano Concerto live with orchestra."),
}

def video_block(slug):
    v = VIDEOS.get(slug)
    if not v: return "", None
    vid, name, desc, up, dur, lead = v
    thumb = "https://i.ytimg.com/vi/%s/hqdefault.jpg" % vid
    html_ = ('<section class="shop-section"><div class="wrap"><div class="opu-video"><h2>Watch: %s</h2><p class="muted">%s</p>'
             '<a class="opu-yt" href="https://www.youtube.com/watch?v=%s" data-yt="%s" aria-label="Play video: %s">'
             '<img src="%s" width="480" height="360" loading="lazy" decoding="async" alt="Video thumbnail: %s"><span class="opu-yt-play" aria-hidden="true">&#9654;</span></a></div></div></section>'
             % (esc(name), esc(lead), vid, vid, attr(name), thumb, attr(name)))
    ld = {"@context": "https://schema.org", "@type": "VideoObject", "name": name, "description": desc, "thumbnailUrl": thumb,
          "uploadDate": up, "embedUrl": "https://www.youtube-nocookie.com/embed/" + vid, "url": "https://www.youtube.com/watch?v=" + vid,
          "inLanguage": "en"}
    if dur: ld["duration"] = dur
    return html_, ld

def webpage_ld(slug, title, desc):
    return {"@context": "https://schema.org", "@type": "WebPage", "name": title, "description": desc,
            "url": "%s/shop/%s.html" % (SITE, slug), "dateModified": UPDATED_ISO,
            "author": dict(_eeat.PERSON), "reviewedBy": dict(_eeat.PERSON)}

def page(slug, title, desc, h1, eyebrow, sub, body, lds, crumb, canon=None):
    N.SEEN.clear(); SEEN_FOR.clear(); PAGE_TEXT.clear()
    title = FRESH.get(slug, title)
    assert len(title) <= 60, (slug, len(title), title)
    assert 110 <= len(desc) <= 155, (slug, len(desc), desc)
    canon = canon or "%s/shop/%s.html" % (SITE, slug)
    og = ('<title>%s</title>\n<meta name="description" content="%s">\n<link rel="canonical" href="%s">\n'
          '<meta property="og:title" content="%s">\n<meta property="og:description" content="%s">\n<meta property="og:type" content="website">\n'
          '<meta property="og:url" content="%s">\n<meta property="og:image" content="%s/images/og-adult-piano-lessons-dr-maria-pisarenko.jpg">\n'
          '<meta property="og:image:alt" content="Dr. Maria Pisarenko, DMA, concert pianist, at the piano. Online Piano University: piano lessons for adults.">\n'
          '<meta property="og:site_name" content="Online Piano University">\n<meta name="twitter:card" content="summary_large_image">\n'
          '<meta name="twitter:title" content="%s">\n<meta name="twitter:description" content="%s">\n<meta name="twitter:image" content="%s/images/og-adult-piano-lessons-dr-maria-pisarenko.jpg">\n'
          % (attr(title), attr(desc), canon, attr(title), attr(desc), canon, SITE, attr(title), attr(desc), SITE))
    cl = '<link rel="canonical" href="%s">\n' % canon
    og = og.replace(cl, cl + '<link rel="alternate" hreflang="en" href="%s">\n<link rel="alternate" hreflang="x-default" href="%s">\n' % (canon, canon), 1)
    vid_html, vid_ld = video_block(slug)
    lds = list(lds) + [webpage_ld(slug, title, desc)] + ([vid_ld] if vid_ld else [])
    ld = "\n".join('<script type="application/ld+json">%s</script>' % jd(o) for o in lds)
    crumbs = '<p class="shop-crumb"><a href="../index.html">Home</a> / %s</p>' % crumb
    hero = ('<section class="pagehero"><div class="wrap">%s<span class="eyebrow" style="color:var(--gold)">%s</span><h1>%s</h1>'
            '<p class="sub">%s</p><p class="aff-note" role="note"><strong>Affiliate disclosure.</strong> %s</p>%s'
            '<p class="illus-note">%s</p>%s</div></section>'
            % (crumbs, esc(eyebrow), esc(h1), sub, DISC, intl_note(), ILLUS_NOTE,
               '<p class="updated-line">Updated <time datetime="2026-11">November 2026</time></p>' if slug in FRESH else ''))
    mid = BLOCKS["mid"]
    return (HEAD_PRE + og + HEAD_MID + ld + "\n</head>\n<body class=\"shop-page\">\n\n" + HEADER + "\n" + BLOCKS["top"] + hero + "\n" + BANNER + "\n" +
            shop_nav(slug) + "\n" + '<div class="wrap">' + _eeat.BOX + '</div>' + "\n" +
            body + "\n" + vid_html + mid + "\n" + CAPTURE + "\n" + BLOCKS["ages"] + "\n" + BLOCKS["bottom"] + "\n" + cb.SCRIPT + "\n" + FOOTER +
            "\n\n" + SCRIPTS + "\n</body>\n</html>\n")

def section(inner, narrow=False):
    return '<section class="shop-section"><div class="wrap">%s</div></section>' % inner

def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

def tiers_html(products, cat, group=None):
    out = []; idx = 0
    for key, label in TIERS:
        ps = [p for p in products if p["tier"] == key]
        if not ps: continue
        out.append('<div class="tier-head" id="%s"><h3>%s</h3><span>%d picks</span></div><div class="pgrid">' % (key, label, len(ps)))
        for p in ps:
            out.append(card(p, idx, cat, group, tier_tag=False)); idx += 1
        out.append("</div>")
    return "".join(out)

def merged(cats):
    seen, out = set(), []
    for c in cats:
        for p in DATA:
            if p["category"] == c and p["asin"] not in seen:
                seen.add(p["asin"]); out.append(p)
    return out

def pick(asins):
    missing = [a for a in asins if a not in BY_ASIN]
    assert not missing, ("ASIN(s) not in products.json", missing)
    return [BY_ASIN[a] for a in asins]

def prods_of(pg):
    return pick(pg["asins"]) if pg.get("asins") else merged(pg["cats"])

REPORT = []

def build_category(pg):
    prods = prods_of(pg)
    if not prods: return None
    slug = pg["slug"]
    assert len(prods) >= 6, (slug, "thin page", len(prods))
    look, learn, pickq, faqq = pg["q"]
    why = D.WHY_GIFT if slug in D.GIFT_SLUGS else D.WHY
    crit = "".join("<li>%s</li>" % c for c in pg["criteria"])
    links = D.LINKS.get(slug, [])
    morelinks = ""
    if links:
        morelinks = '<p class="shop-links">' + " ".join('<a class="btn dark" href="%s">%s</a>' % (h, esc(t)) for h, t in links) + "</p>"
    body = section(
        ST.quick_box(slug) +
        head_block(slug, top3_html(prods, slug)) +
        '<div class="shop-prose"><p class="lead">%s</p></div>' % esc(pg["intro"]) +
        '<div class="howbox"><h2>Why trust a concert pianist&#39;s picks?</h2><p style="margin:0">%s</p></div>' % esc(why) +
        '<div class="howbox"><h2>%s</h2><ul>%s</ul></div>' % (esc(look), crit) +
        '<div class="howbox"><h2>%s</h2><p style="margin:0">%s</p></div>' % (esc(learn), esc(D.LEARN[slug])) +
        '<h2 style="margin-top:40px">%s</h2>' % esc(pickq) +
        tiers_html(prods, slug) +
        (('<div class="shop-prose">%s</div>' % D.DEPTH[slug]) if slug in D.DEPTH else "") +
        '<h2 style="margin-top:40px">%s</h2><div class="shop-faq">%s</div>%s' % (esc(faqq), faq_html(pg["faqs"]), morelinks) +
        ST.see_also(slug) + read_next(slug) +
        '<h2 style="margin-top:40px">What else might you need?</h2>' + related_html(pg["related"]) +
        OPU_PATH + AUTHOR)
    lds = [item_list_ld(prods, pg["h1"]), faq_ld(pg["faqs"]), crumb_ld(pg["label"], slug)] + ([BOOK.ld()] if slug in BOOK.FIRST_SLUGS else [])
    html_ = page(slug, pg["title"], pg["desc"], pg["h1"], "Chosen by a concert pianist", esc(pg["answer"]), body, lds,
                 '<a href="index.html">Shop</a> / %s' % esc(pg["label"]))
    (OUT / (slug + ".html")).write_text(html_, encoding="utf-8")
    REPORT.append((slug + ".html", pg["title"], pg["desc"], len(prods)))
    return prods

def band_of(p):
    x = p["price_usd_seen"] or 0
    return x

def guide_sections(sections, cat):
    out = []; idx = 0; total = []
    for sec in sections:
        title, intro, prods = sec[0], sec[1], sec[2]
        sid = sec[3] if len(sec) > 3 else slugify(title)
        if not prods: continue
        out.append('<div class="tier-head" id="%s"><h3>%s</h3><span>%d picks</span></div>' % (sid, esc(title), len(prods)))
        if intro: out.append('<p class="lead" style="margin:0 0 14px">%s</p>' % esc(intro))
        out.append('<div class="pgrid">')
        for p in prods:
            out.append(card(p, idx, cat, tier_tag=False)); idx += 1; total.append(p)
        out.append("</div>")
    return "".join(out), total

def band_sections(pool, bands, cap=9):
    res = []
    for label, lo, hi, intro in bands:
        ps = [p for p in pool if p["price_usd_seen"] and lo <= p["price_usd_seen"] < hi]
        by = collections.OrderedDict()
        for p in ps: by.setdefault(p["category"], []).append(p)
        picks = []
        while len(picks) < cap and any(by.values()):
            for k in list(by):
                if by[k] and len(picks) < cap: picks.append(by[k].pop(0))
        res.append((label, intro, picks))
    return res

def gift_pool(extra_asins):
    seen, out = set(), []
    for p in pick(extra_asins) + [p for p in DATA if p["use_case"] in ("gift", "home", "luxury")]:
        if p["asin"] not in seen:
            seen.add(p["asin"]); out.append(p)
    return out

# 2026-12-22: the author's own book, on the teachers' gift guide (top Google landing page)
TEACHER_BOOK_BOX = '<div class="howbox" style="margin:22px 0"><h2 style="font-size:1.12rem;margin:0 0 6px">A book by the author of this guide</h2><p style="margin:0 0 8px">Easy Christmas Piano for Adults has 15 carols arranged for adult beginners by a concert pianist. Each carol comes with its own video lesson.</p><p style="margin:0"><a href="../books.html">See the book</a></p></div>'

def build_guide(slug):
    g = GUIDES[slug]
    sections = g["sections"](pick, gift_pool, band_sections)
    inner, total = guide_sections(sections, slug)
    assert len(total) >= 6, (slug, "thin page", len(total))
    body = section(
        ST.quick_box(slug) +
        head_block(slug, top3_html(None, slug, [(sec[0], sec[2][0]) for sec in sections if sec[2]][:3])) +
        '<div class="shop-prose">%s</div>' % g["intro_html"] +
        (TEACHER_BOOK_BOX if slug == "gifts-for-piano-teachers" else "") +
        (GIFT_CARD if g.get("gift_card") else "") +
        '<div class="howbox"><h2>%s</h2><p style="margin:0">%s</p></div>' % (esc(g.get("q_why", "Why trust a concert pianist's list?")),
                                                                           esc(D.WHY_GIFT if g.get("gift", True) else D.WHY)) +
        '<h2 style="margin-top:40px">%s</h2>' % esc(g["q_pick"]) + inner +
        '<h2 style="margin-top:40px">%s</h2><div class="shop-faq">%s</div>' % (esc(g["q_faq"]), faq_html(g["faqs"])) +
        ST.see_also(slug) + read_next(slug) +
        '<h2 style="margin-top:40px">What else might you like?</h2>' + related_html(g["related"]) + OPU_PATH + AUTHOR)
    lds = [item_list_ld(total, g["h1"]), faq_ld(g["faqs"]), crumb_ld(g["label"], slug)]
    html_ = page(slug, g["title"], g["desc"], g["h1"], g["eyebrow"], esc(g["answer"]), body, lds, '<a href="index.html">Shop</a> / %s' % esc(g["label"]))
    (OUT / (slug + ".html")).write_text(html_, encoding="utf-8")
    REPORT.append((slug + ".html", g["title"], g["desc"], len(total)))

def build_article():
    a = ARTICLE
    dp = [BY_ASIN[x] for x in a["picks"] if x in BY_ASIN]
    sections = [("Budget picks", None, [p for p in dp if p["tier"] == "budget"]),
                ("Mid-range picks", None, [p for p in dp if p["tier"] == "mid"]),
                ("Premium picks", None, [p for p in dp if p["tier"] == "premium"])]
    picks_html, total = guide_sections(sections, "which-digital-piano-to-buy")
    body = section(head_block("which-digital-piano-to-buy", top3_html(dp, "which-digital-piano-to-buy")) +
                   '<div class="shop-prose">%s</div>' % a["html_before"] + picks_html +
                   '<div class="shop-prose">%s</div>' % a["html_after"] +
                   '<h2 style="margin-top:40px">What else do adults ask about buying a digital piano?</h2><div class="shop-faq">%s</div>' % faq_html(a["faqs"]) +
                   read_next("which-digital-piano-to-buy") +
                   '<h2 style="margin-top:40px">What else might you need?</h2>' + related_html(a["related"]) + OPU_PATH + AUTHOR)
    lds = [item_list_ld(total, a["h1"]), faq_ld(a["faqs"]), crumb_ld(a["label"], "which-digital-piano-to-buy")]
    page_html = page("which-digital-piano-to-buy", a["title"], a["desc"], a["h1"], "A teacher's buying guide", a["sub"], body, lds,
                     '<a href="index.html">Shop</a> / %s' % esc(a["label"]))
    (OUT / "which-digital-piano-to-buy.html").write_text(page_html, encoding="utf-8")
    REPORT.append(("which-digital-piano-to-buy.html", a["title"], a["desc"], len(total)))
    words = len(re.sub(r"<[^>]+>", " ", a["html_before"] + a["html_after"]).split())
    print("article words (excluding product cards and FAQ):", words)

# ---------------------------------------------------------------- hub
NEEDS = [("Browse all pianos", "pianos", "digital-piano-console", "Digital, wooden-key, stage and digital grand."),
         ("Start learning", "digital-pianos", "digital-piano-portable", "A piano with weighted keys."),
         ("Practice quietly", "headphones-for-piano", "headphones", "Headphones for any hour."),
         ("Sit correctly", "piano-benches-and-stands", "piano-bench", "Benches at the right height."),
         ("Record yourself", "record-yourself-playing", "usb-microphone", "Microphones, mounts, light."),
         ("Gifts", "gifts-for-pianists", "gift-box", "Gift ideas by size of gift."),
         ("Home & decor", "music-home-decor", "wall-art", "Piano decor for a music corner."),
         ("Wellbeing", "music-and-wellbeing", "singing-bowl", "Listening gear and books.")]

# words only, never numbers; groups come from the products.json tier field
BUDGETS = [("budget-small", "Small gifts", "Clips, journals, metronomes and music socks: small things used every week.", ("budget",),
            ["0793584744", "B07DK7PDFH", "B0B12CJC6G", "B0DGNV226S"]),
           ("budget-mid", "Mid-range", "A better pedal, a bench, studio headphones or a classic metronome.", ("mid",),
            ["B00HVLUR54", "B000K19HYY", "B0D945K8FN", "B0C7GR2YKZ"]),
           ("budget-splurge", "Splurge", "A digital piano to keep, reference headphones or a great box set.", ("premium", "luxury"),
            ["B08V95SZD8", "B08J9MVB6W", "B0086WQNZ0", "B07N3S4X3P"])]

HOLIDAY = [("🎄", "Christmas gifts for pianists", "christmas-gifts-for-pianists.html"),
           ("🕎", "Hanukkah gifts for musicians", "christmas-gifts-for-pianists.html#hanukkah-gifts-for-musicians"),
           ("🧦", "Stocking stuffers for musicians", "stocking-stuffers-for-musicians.html"),
           ("🎶", "Gifts for music lovers", "gifts-for-music-lovers.html"),
           ("🍎", "Gifts for music teachers", "gifts-for-piano-teachers.html"),
           ("🎹", "Gifts for adult beginners", "gifts-for-adult-beginners.html"),
           ("🎆", "Start piano in 2027", "start-piano-in-2027.html"),
           ("🎹", "The complete piano gift", "complete-piano-gift.html")]

HUB_FAQS = [("Is this an online piano store?", "Yes, a curated one: it is my store of recommendations. You browse here, and every purchase happens on Amazon, which sells, ships and handles returns. I choose each item as a concert pianist who teaches adults."),
            ("What should an adult beginner buy first?", "An 88-key digital piano with weighted keys, a sustain pedal, an adjustable bench and a pair of closed-back headphones. Nothing else is needed to start."),
            ("Which piano accessories do I really need?", "A piano-style sustain pedal, an adjustable bench, headphones and a light for the page. A metronome, a book clip and a dust cover come next."),
            ("Are these affiliate links?", "Yes. As an Amazon Associate I earn from qualifying purchases, at no extra cost to you. I do not print prices; open the listing on Amazon to check today's price.")]

def build_hub():
    h = HUB
    all_cat_pages = [pg for pg in C.PAGES if prods_of(pg)]
    cat_pages = [pg for pg in all_cat_pages if pg["slug"] not in TECH.TECH_SLUGS]
    tech_pages = [pg for pg in all_cat_pages if pg["slug"] in TECH.TECH_SLUGS]
    cat_guides = [(k, v) for k, v in GUIDES.items() if v.get("category")]
    gift_guides = [(k, v) for k, v in GUIDES.items() if not v.get("category")]
    catcard = lambda s, ico, lab, bl: '<a class="catcard" href="%s.html"><div class="ico">%s</div><h3>%s</h3><p>%s</p></a>' % (s, ico, esc(lab), esc(bl))
    cats = catcard("pianos", "🎹", "Pianos Department", "Digital, wooden-key, stage and digital grand pianos, budget to luxury.")
    cats += "".join(catcard(k, v["icon"], v["label"], v["blurb"]) for k, v in cat_guides)
    cats += "".join(catcard(pg["slug"], pg["icon"], pg["label"], pg["blurb"]) for pg in cat_pages)
    guides = "".join(catcard(k, v.get("icon", "🎁"), v["label"], v["blurb"]) for k, v in gift_guides)
    guides += catcard("which-digital-piano-to-buy", "🎹", "Which Digital Piano to Buy", "A long guide for adult beginners.")
    guides += catcard("start-piano-in-2027", "🎆", "Start Piano in 2027", "A first-month plan, what to buy first and lessons.")
    guides += catcard(CG.SLUG, "🎹", CG.LABEL, "An instrument, private lessons and the method book, in three gift sets.")
    needs = "".join('<a class="needcard" href="%s.html"><img src="../images/shop/types/%s.svg" width="600" height="450" loading="lazy" decoding="async" '
                    'alt="Illustration for %s: %s"><h3>%s</h3><p>%s</p></a>'
                    % (s, ty, attr(lab.lower()), attr(TYPES_ALT(ty)), esc(lab), esc(bl)) for lab, s, ty, bl in NEEDS)
    brow = "".join('<a class="budgetcard" href="#%s"><span class="lvl">Shop by budget</span><h3>%s</h3><p>%s</p></a>' % (bid, esc(lab), esc(bl))
                   for bid, lab, bl, tiers, _ in BUDGETS)
    bgroups = ""; k = 0
    for bid, lab, bl, tiers, asins in BUDGETS:
        ps = pick(asins)
        assert all(p["tier"] in tiers for p in ps), (bid, [(p["asin"], p["tier"]) for p in ps])
        bgroups += '<div class="tier-head" id="%s"><h3>%s</h3><span>%d picks</span></div><div class="pgrid">' % (bid, esc(lab), len(ps))
        for p in ps:
            bgroups += card(p, k, "budget-" + bid); k += 1
        bgroups += "</div>"
    hol = "".join('<a href="%s"><span aria-hidden="true">%s</span>%s</a>' % (href, ico, esc(t)) for ico, t, href in HOLIDAY)
    hol += '<a href="../gift-certificate.html"><span aria-hidden="true">🎁</span>Gift online lessons</a>'
    tops = pick(h["top"])
    top_html = '<div class="pgrid">' + "".join(card(p, i, "top-picks") for i, p in enumerate(tops)) + "</div>"
    body = (section(xmas_lead("index") + '<div class="shop-prose"><p class="lead">%s</p></div>' % esc(h["intro"]) + P.START_HERE + BOOK.card("index", BOOK.HER_OWN) +
                    '<h2 style="margin-top:30px">What do you need today?</h2><p class="muted">Shop by need: start with the problem you want to solve.</p>' +
                    '<div class="needgrid">%s</div>' % needs +
                    GIFT_CARD + xmas_pair("index") + Y27.strip("index") +
                    '<div class="holiday-strip"><h2>Which holiday gift should you give a musician?</h2>'
                    '<p>Christmas, Hanukkah and small gifts for the stocking, chosen by a concert pianist.</p><div class="holrow">%s</div></div>' % hol) +
            section('<h2>Which department are you shopping for?</h2><p class="muted">Each page starts with the question a buyer asks and ends with a way into the lessons.</p>'
                    '<div class="catgrid">%s</div>' % cats +
                    '<div class="howbox"><h2>Why trust a concert pianist&#39;s store?</h2><p style="margin:0">%s</p></div>' % esc(D.WHY)) +
            section('<h2 id="music-tech">Which music tech and home studio gear do you need?</h2><p class="muted">For adults who want to record themselves, read music from a tablet or connect a keyboard to a computer. The gear is optional; the course is free.</p>'
                    '<div class="catgrid">%s</div>' % "".join(catcard(pg["slug"], pg["icon"], pg["label"], pg["blurb"]) for pg in tech_pages)) +
            section("<h2>Where should a new pianist start?</h2><p class=\"muted\">My top picks: eight places to start, each described only by its own listing.</p>" + top_html) +
            section('<h2>How much do you want to spend?</h2><p class="muted">Shop by budget, described in words. Open any listing on Amazon to see today&#39;s price.</p>'
                    '<div class="budgetgrid">%s</div>' % brow + bgroups) +
            section('<h2>Which gift guide fits the person you are shopping for?</h2><div class="catgrid">%s</div>' % guides +
                    '<div class="teaser" style="margin-top:20px"><div style="font-size:2.2rem" aria-hidden="true">🎼</div><h3>Online Piano University Collection &mdash; coming soon</h3>'
                    '<p style="margin:0">Things made for my own students, to go with the free course and the upcoming method books. Join the email list below to hear first.</p></div>') +
            section('<h2>What do buyers ask about this online piano store?</h2><div class="shop-faq">%s</div>' % faq_html(HUB_FAQS)) +
            section('<h2>Do you need to buy anything to begin?</h2><p>No. The course is free, and I write back on your playing.</p>'
                    '<p class="shop-links"><a class="btn" href="../free-course.html">&#9654; Free 41-lesson course</a> <a class="btn dark" href="../lessons.html">Private online lessons</a> <a class="btn dark" href="../submit.html">Feedback on your playing</a> <a class="btn dark" href="../books.html">Books &amp; Gear</a></p>' +
                    read_next("index") + OPU_PATH + AUTHOR))
    coll = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Online Piano Store", "alternateName": h["h1"],
            "url": SITE + "/shop/", "description": h["desc"],
            "about": "Piano gear, piano accessories and music gifts recommended by Dr. Maria Pisarenko, D.M.A.",
            "isPartOf": {"@type": "WebSite", "name": "Online Piano University", "url": SITE + "/"},
            "publisher": {"@type": "Organization", "name": "Online Piano University", "url": SITE + "/"}}
    allpages = [(k, v["label"]) for k, v in cat_guides] + [(pg["slug"], pg["label"]) for pg in cat_pages] + [(pg["slug"], pg["label"]) for pg in tech_pages] + [(k, v["label"]) for k, v in gift_guides] + \
               [("which-digital-piano-to-buy", "Which Digital Piano to Buy"), ("start-piano-in-2027", "Start Piano in 2027"), (CG.SLUG, CG.LABEL)]
    il = {"@context": "https://schema.org", "@type": "ItemList", "name": "Online piano store departments",
          "itemListElement": [{"@type": "ListItem", "position": k + 1, "name": lab, "url": "%s/shop/%s.html" % (SITE, s)}
                              for k, (s, lab) in enumerate(allpages)]}
    bl = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Online Piano University", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Shop", "item": SITE + "/shop/"}]}
    html_ = page("index", h["title"], h["desc"], h["h1"], "Online piano store", esc(h["answer"]), body, [coll, il, bl, faq_ld(HUB_FAQS)], "Shop",
                 canon=SITE + "/shop/")
    (OUT / "index.html").write_text(html_, encoding="utf-8")
    REPORT.append(("index.html", h["title"], h["desc"], len(tops)))

def build_pianos_hub():
    ctx = dict(esc=esc, section=section, faq_html=faq_html, related_html=related_html, read_next=read_next, tiers_html=tiers_html, pick=pick)
    body, faqs, ladder = P.pianos_body(ctx)
    body_top = section(head_block("pianos", top3_html(ladder, "pianos")))
    title = "Pianos: Digital, Wooden-Key, Stage and Grand Pianos"
    desc = "Shop digital pianos, wooden-key home pianos, digital grands, stage pianos and keyboards, budget to luxury, chosen by a concert pianist who teaches adults."
    h1 = "Pianos: Digital, Wooden-Key, Stage and Grand Pianos"
    answer = ("The best piano for an adult starts with weighted keys and a real piano sound. This department takes you from a portable digital piano "
              "to a home cabinet, a wooden-key console, a digital grand and a stage piano, and says which one fits your room and your budget.")
    lds = [item_list_ld(ladder, h1), faq_ld(faqs), crumb_ld("Pianos", "pianos")]
    html_ = page("pianos", title, desc, h1, "The piano department", esc(answer), body_top + body + AUTHOR_SECTION(), lds, '<a href="index.html">Shop</a> / Pianos')
    (OUT / "pianos.html").write_text(html_, encoding="utf-8")
    REPORT.append(("pianos.html", title, desc, len(ladder)))

def AUTHOR_SECTION():
    return section(OPU_PATH + AUTHOR)


def TYPES_ALT(ty):
    return SI.TYPES[ty][1]

def main():
    OUT.mkdir(exist_ok=True)
    build_hub()
    build_pianos_hub()
    for pg in C.PAGES: build_category(pg)
    for s in GUIDES: build_guide(s)
    build_article()
    Y27.build(globals())
    CG.build(globals())
    for r in REPORT: print("%-38s %3d  %2d | %-55s %3d | %s" % (r[0], r[3], len(r[1]), r[1], len(r[2]), r[2]))
    t = [r[1] for r in REPORT]; d = [r[2] for r in REPORT]
    assert len(set(t)) == len(t), "duplicate titles"
    assert len(set(d)) == len(d), "duplicate descriptions"

def write_blog_map():
    """Tell the blog which shop page an article should send buyers to (inverse of S.BLOG) and what each page is called, then re-apply."""
    labels = {pg["slug"]: pg["label"] for pg in C.PAGES}
    labels.update({k: v["label"] for k, v in GUIDES.items()})
    labels["pianos"] = "Pianos"; labels["which-digital-piano-to-buy"] = "Which digital piano to buy"; labels["start-piano-in-2027"] = "Start piano in 2027"; labels[CG.SLUG] = CG.LABEL
    inv = {}
    for page, arts in S.BLOG.items():
        for a in arts: inv.setdefault(a, []).append(page)
    (HERE / "blog" / "_shop_map.json").write_text(json.dumps({"labels": labels, "inverse": inv}, indent=1, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
    spec_ = importlib.util.spec_from_file_location("shoplinks", HERE / "blog" / "_shop_links.py")
    sl = importlib.util.module_from_spec(spec_); spec_.loader.exec_module(sl); sl.main()

if __name__ == "__main__":
    main()
    write_blog_map()
