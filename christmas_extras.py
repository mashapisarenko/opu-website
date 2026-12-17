# -*- coding: utf-8 -*-
"""Idempotent: FN page patch, sitemap-video, llms.txt/llms-full.txt, inbound links. Run after make_christmas_lesson_pages.py"""
import re, html, pathlib, json
import make_christmas_lesson_pages as M
HERE = M.HERE
ALL = [M.parse(c) for c in M.ORDER]
READY = [d for d in ALL if d["vid"]]
SITE = M.SITE

def desc_of(d):
    ki = M.key_info(d)
    return ("Learn how to play %s on piano%s: an easy video tutorial for adult beginners with Dr. Maria Pisarenko, DMA, plus the carol's story, chapters and sheet music."
            % (d["short"], (" in %s, %s beats in a bar" % (ki[0], ki[1])) if ki else ""))

# 1. FN page patch
fn = HERE/"christmas/how-to-play-the-first-noel.html"
t = fn.read_text(encoding="utf-8")
if "Play along with me</h2>" not in t:
    t = t.replace('"name": "Blog",\n   "item": "https://onlinepianouniversity.com/blog/"', '"name": "Easy Christmas Piano Lessons",\n   "item": "https://onlinepianouniversity.com/christmas/"')
    t = t.replace('<a href="../blog/index.html">&larr; Blog</a>', '<a href="index.html">&larr; Easy Christmas Piano Lessons</a>')
    t = t.replace('<h2>Chapters</h2>', '<h2>Play along with me</h2>\n<p>When you are ready, play The First Noel with me: <a href="https://www.youtube.com/watch?v=%s" target="_blank" rel="noopener">the play-along video with the score on screen</a>.</p>\n\n<h2>Chapters</h2>' % M.PLAYALONG["FN"], 1)
    t = t.replace('Easy Christmas Piano for Adults</a>, 15 favorite carols', 'Easy Christmas Piano for Adults</a> (paperback; also on <a href="%s" target="_blank" rel="noopener sponsored">Kindle</a>), 15 favorite carols' % M.KINDLE, 1)
    i = [d["code"] for d in ALL].index("FN")
    nav = ""
    prev, nxt = ALL[i-1], ALL[i+1]
    if prev["vid"]: nav += '<li><a href="%s">Previous lesson: %s</a></li>\n' % (prev["page"], html.escape(prev["short"]))
    if nxt["vid"]: nav += '<li><a href="%s">Next lesson: %s</a></li>\n' % (nxt["page"], html.escape(nxt["short"]))
    nav += '<li><a href="index.html">All 15 Easy Christmas Piano lessons for adults</a></li>\n'
    t = t.replace('<h2>Keep going</h2>\n<ul>\n', '<h2>Keep going</h2>\n<ul>\n' + nav, 1)
    fn.write_text(t, encoding="utf-8")
else:
    # refresh prev/next nav
    i = [d["code"] for d in ALL].index("FN")
    for lab, d in (("Previous", ALL[i-1]), ("Next", ALL[i+1])):
        if d["vid"] and ("%s lesson: " % lab) not in t:
            t = t.replace('<h2>Keep going</h2>\n<ul>\n', '<h2>Keep going</h2>\n<ul>\n<li><a href="%s">%s lesson: %s</a></li>\n' % (d["page"], lab, html.escape(d["short"])), 1)
    fn.write_text(t, encoding="utf-8")

t = fn.read_text(encoding="utf-8")
if "Free sheet music on screen" not in t:
    t = t.replace('<h2>The story of The First Noel</h2>', M.FREE_LINE + '<h2>The story of The First Noel</h2>', 1)
    q = '<h3>Where do I get the sheet music for The First Noel?</h3>'
    t = t.replace(q, '<h3>Do I need to buy sheet music?</h3>\n<p>%s</p>\n' % html.escape(M.FREE_A).replace("&#x27;", "&#x27;") + q, 1)
    t = t.replace('   "name": "Where do I get the sheet music for The First Noel?"', '   "name": "Do I need to buy sheet music?",\n   "acceptedAnswer": {"@type": "Answer", "text": %s}\n  },\n  {\n   "@type": "Question",\n   "name": "Where do I get the sheet music for The First Noel?"' % json.dumps(M.FREE_A), 1)
    fn.write_text(t, encoding="utf-8")

# 2. sitemap-video
sv = HERE/"sitemap-video.xml"
s = sv.read_text(encoding="utf-8")
s = re.sub(r"<url><loc>%s/christmas/[^<]*</loc>.*?</url>\n" % re.escape(SITE), "", s, flags=re.S)
rows = ""
for d in READY:
    rows += ("<url><loc>%s/christmas/%s</loc>\n<video:video><video:thumbnail_loc>https://i.ytimg.com/vi/%s/maxresdefault.jpg</video:thumbnail_loc>"
             "<video:title>%s</video:title><video:description>%s</video:description><video:player_loc>https://www.youtube.com/embed/%s</video:player_loc>"
             "<video:duration>%d</video:duration><video:publication_date>2026-12-17</video:publication_date></video:video>\n</url>\n") % (
        SITE, d["page"], d["vid"], html.escape(d["title_page"]), html.escape(desc_of(d)), d["vid"], d["secs"])
s = s.replace("</urlset>", rows + "</urlset>")
sv.write_text(s, encoding="utf-8")

# 3. llms
BEG, END = "<!-- christmas-lessons:start -->", "<!-- christmas-lessons:end -->"
def put(path, block, anchor):
    f = HERE/path; x = f.read_text(encoding="utf-8")
    x = re.sub(re.escape(BEG)+".*?"+re.escape(END)+"\n?", "", x, flags=re.S)
    i = x.index(anchor)
    f.write_text(x[:i] + BEG + "\n" + block + END + "\n\n" + x[i:], encoding="utf-8")
lt = "## Easy Christmas piano lessons for adults\n\n- [Easy Christmas Piano Lessons for Adults: all carol tutorials](%s/christmas/): %d video lessons for adults teaching themselves, by Dr. Maria Pisarenko, DMA, each with the carol's story, chapters, a play-along and the sheet music (her book Easy Christmas Piano for Adults).\n" % (SITE, len(READY))
for d in READY:
    lt += "- [%s](%s/christmas/%s): %s\n" % (d["title_page"], SITE, d["page"], M.short_line(d))
put("llms.txt", lt, "## About & press")
lf = "## Easy Christmas Piano Lessons for Adults\n\nURL: %s/christmas/\n\nVideo lessons for adults who are teaching themselves, with Dr. Maria Pisarenko, DMA. Each lesson page has the YouTube video, the story of the carol, how to start, chapters, a transcript and the sheet-music source (the book Easy Christmas Piano for Adults, paperback and Kindle).\n\n" % SITE
for d in READY:
    lf += "### %s\n\nURL: %s/christmas/%s\n\n%s\n\n" % (d["title_page"], SITE, d["page"], d["story"].replace("\n", " "))
put("llms-full.txt", lf, "## Online Piano Store")

# 4. inbound links
b = HERE/"books.html"; x = b.read_text(encoding="utf-8")
if 'href="christmas/index.html"' not in x:
    x = x.replace('<span class="muted">Play-along videos, free on YouTube</span></p>', '<span class="muted">Play-along videos, free on YouTube</span></p>\n        <p class="bf-links"><a href="christmas/index.html">&#9654; Easy Christmas piano lessons for adults</a><span class="muted">One lesson page for each carol</span></p>', 1)
    b.write_text(x, encoding="utf-8")
for f, extra in (("blog/15-christmas-carols-adult-beginner-can-play.html", ""), ("blog/the-first-noel-and-hark-the-herald-angels-sing.html", "")):
    p = HERE/f; x = p.read_text(encoding="utf-8")
    if "../christmas/index.html" not in x and "<!-- read-next -->" in x:
        x = x.replace("<!-- read-next -->", '<p>Video lessons for every carol are collected in <a href="../christmas/index.html">Easy Christmas Piano Lessons for Adults</a>.</p>\n<!-- read-next -->', 1)
        p.write_text(x, encoding="utf-8")
print("extras done", [d["code"] for d in READY])
