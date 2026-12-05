# -*- coding: utf-8 -*-
"""Her own book on the gift pages (written 2026-12-05): a card near the top of the three Christmas/gift guides.
Called from make_shop_pages.py (head_block -> BOOK.strip(slug)) and shop_complete_gift.py (BOOK.card()).
Rules: her own cover is allowed (it is her book, unlike Amazon product photos); no price on shop pages (the shop never prints Amazon prices);
the Associate disclosure sits next to the link; data-asin goes on the BUTTON only, never on an a.pimg (js/shop.js would swap the cover for an Amazon photo)."""
ASIN = "B0HTW91GNG"
TAG = "musicalgalaxi-20"
URL = "https://www.amazon.com/dp/%s?tag=%s" % (ASIN, TAG)
BOOK_SLUGS = {"christmas-gifts-for-pianists", "gifts-for-adult-beginners", "gifts-for-pianists", "stocking-stuffers-for-musicians"}
FIRST_SLUGS = {"piano-books-and-sheet-music"}   # the book goes BEFORE the top-3 on the books department
IMG = "../images/easy-christmas-piano-for-adults-cover"

def card(cat, eyebrow="The first thing to play on a new piano"):
    return ('<aside class="bookpick" id="christmas-book" aria-label="My Christmas piano book">'
            '<a class="bp-cover" href="../books.html#christmas-book" tabindex="-1">'
            '<picture><source type="image/webp" srcset="%(i)s-600.webp 600w, %(i)s-1200.webp 1200w" sizes="150px">'
            '<img src="%(i)s-600.jpg" width="600" height="776" loading="lazy" decoding="async" '
            'alt="Front cover of Easy Christmas Piano for Adults by Dr. Maria Pisarenko: 15 favorite Christmas carols with their stories and paintings"></picture></a>'
            '<div><p class="bp-eyebrow">%(e)s</p>'
            '<h3>Easy Christmas Piano for Adults</h3>'
            '<p>My own book, for adults learning on their own: 15 favorite Christmas carols, each with its story, a painting from the National Gallery of Art '
            'or the Met, and a QR code so you can hear it before you play. Paperback, 50 pages, full color.</p>'
            '<p style="margin:0"><a class="btn shop-btn" href="%(u)s" rel="sponsored nofollow noopener" target="_blank" data-asin="%(a)s" data-category="%(c)s">See my book on Amazon</a> '
            '<a class="btn ghost" href="../books.html#christmas-book">More about the book</a></p>'
            '<p class="bp-disc">As an Amazon Associate I earn from qualifying purchases.</p></div></aside>'
            % {"i": IMG, "u": URL, "a": ASIN, "c": cat, "e": eyebrow})

HER_OWN = "Her own book: by Dr. Maria Pisarenko"

def strip(slug):
    return card(slug) if slug in BOOK_SLUGS else ""

def first(slug):
    """books department: her own book, flagged, ahead of everything else"""
    return card(slug, HER_OWN) if slug in FIRST_SLUGS else ""

def ld():
    return {"@context": "https://schema.org", "@type": "Book",
            "name": "Easy Christmas Piano for Adults: 15 Favorite Christmas Carols with Their Stories and Paintings",
            "author": {"@type": "Person", "name": "Dr. Maria Pisarenko", "url": "https://onlinepianouniversity.com/about.html"},
            "isbn": "9798148231998", "bookFormat": "https://schema.org/Paperback", "numberOfPages": 50, "inLanguage": "en",
            "image": "https://onlinepianouniversity.com/images/easy-christmas-piano-for-adults-cover-1200.jpg",
            "url": URL,
            "offers": {"@type": "Offer", "price": "11.99", "priceCurrency": "USD", "url": URL, "availability": "https://schema.org/InStock"}}
