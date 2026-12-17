# -*- coding: utf-8 -*-
"""Builds christmas/how-to-play-<slug>.html for the 15 carol lessons + christmas/index.html hub.
Data: LESSON_META (title/description/chapters/story), agent7/<CODE>_desc.txt (final published desc),
TRANSCRIPTS_2026-12-17/<CODE>.txt, ffprobe durations, lesson_ids.json (YouTube ids published so far).
Run from opu-website/:  python3 make_christmas_lesson_pages.py
"""
import re, json, html, pathlib, subprocess, os, sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
LV2 = ROOT / "_reels/_shared/lessons_v2"
DL = pathlib.Path(os.path.expanduser("~/mnt/Downloads/YouTube_Carols_Lessons_v2"))
SITE = "https://onlinepianouniversity.com"
BOOK = "https://www.amazon.com/dp/B0HTW91GNG?tag=musicalgalaxi-20"
KINDLE = "https://www.amazon.com/dp/B0HV28CBVT?tag=musicalgalaxi-20"

ORDER = ["SN","AM","OCLC","FN","OIR","IHB","OHN","JB","JW","DH","WW","OCAF","HK","EM","CC"]
PLAYALONG = dict(SN="tEebc8u6gRI",AM="oiAeAnod_Gk",OCLC="Xjg3hoRj7xA",FN="IxRfvtpbOcM",OIR="B_gMiW7WAEA",
  IHB="LipH9w7Lx7Y",OHN="3hW-o970Vno",JB="AlKAVSWKAHs",JW="BOWN0OjxeyA",DH="I7-LJyorjVI",WW="j7Gdo2Y9Gjc",
  OCAF="-d5lw1svxPo",HK="FDnVLwUcrrw",EM="mM7kUJ74jyw",CC="mtkw7Yt-GUc")
IDS = json.loads((HERE / "lesson_ids.json").read_text())

E = html.escape
def esc(s):  # attribute/text safe, keeps apostrophes as entity like the template
    return html.escape(s, quote=True).replace("&#x27;", "&#x27;")

def ts(s):
    m, sec = s.split(":"); return int(m)*60 + int(sec)

# ---------- parse META ----------
meta_txt = (LV2 / "LESSON_META_2026-12-16.md").read_text(encoding="utf-8")
blocks = re.split(r"(?m)^(?=## \d\d · )", meta_txt)
META = {}
for b in blocks:
    m = re.match(r"\s*## \d\d · (\w+) · (.+)", b)
    if not m: continue
    code, name = m.group(1), m.group(2).strip()
    d = {"name": name}
    t = re.search(r"\*\*Title \(\d+\):\*\* `([^`]+)`", b)
    d["title"] = t.group(1) if t else None
    dm = re.search(r"\*\*Description:\*\*\n```\n(.*?)\n```", b, re.S)
    d["desc"] = dm.group(1) if dm else None
    p = re.search(r"mariapisarenko\.com/p/(ec\d+)", b)
    d["ec"] = p.group(1) if p else None
    META[code] = d
META["FN"]["title"] = "How to Play The First Noel on Piano | Easy Tutorial for Adult Beginners"
META["FN"]["ec"] = "ec05"

def desc_for(code):
    f = LV2 / "agent7" / f"{code}_desc.txt"
    if f.exists(): return f.read_text(encoding="utf-8")
    return META[code]["desc"]

def sec(desc, head, nxt):
    m = re.search(r"^%s\n(.*?)\n\n(?=%s)" % (re.escape(head), nxt), desc, re.S | re.M)
    return m.group(1).strip() if m else None

def parse(code):
    d = dict(META[code]); d["code"] = code
    name = d["name"]
    d["short"] = name
    d["slug"] = re.sub(r"[^a-z0-9]+", "-", name.lower().replace("'", "")).strip("-")
    d["page"] = "how-to-play-%s.html" % d["slug"]
    d["title_page"] = d["title"].replace(" | ", " — ")
    tr = (LV2 / "TRANSCRIPTS_2026-12-17" / f"{code}.txt").read_text(encoding="utf-8").splitlines()
    cues = []
    for ln in tr:
        m = re.match(r"(\d+:\d\d) (.*)", ln)
        if m: cues.append((ts(m.group(1)), m.group(2)))
    d["cues"] = cues
    if code == "FN":
        d["chapters"] = [("0:00","Intro: The First Noel easy piano tutorial"),("0:19","The story of The First Noel"),
          ("0:56","How to start The First Noel on piano"),("1:12","Tempo: play The First Noel slower or faster"),
          ("1:23","Play along: The First Noel easy piano"),("2:48","Sheet music in the book and what to play next")]
        d["story"] = " ".join(c[1] for c in cues[:4])
    else:
        desc = desc_for(code)
        d["story"] = sec(desc, "THE STORY", "CHAPTERS")
        ch = re.search(r"^CHAPTERS\n(.*?)\n\n", desc, re.S | re.M).group(1)
        d["chapters"] = [tuple(l.split(" ", 1)) for l in ch.splitlines()]
    # duration
    mp4 = DL / ("FN_lesson_D2v5.mp4" if code == "FN" else f"{code}_lesson_v2.mp4")
    out = subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(mp4)],
                         capture_output=True, text=True).stdout.strip()
    secs = round(float(out))
    d["secs"] = secs
    d["iso"] = "PT%dM%dS" % (secs // 60, secs % 60)
    d["vid"] = IDS.get(code)
    return d

def fmt_date(): return "December 17, 2026"

# ---------- key / time-signature from transcript ----------
WORDS = {"two":"2","three":"3","four":"4","six":"6","twelve":"12"}
def key_info(d):
    for t, c in d["cues"]:
        m = re.search(r"in ([A-G](?:[- ](?:flat|sharp))? (?:major|minor)),? (\w+) beats? in a bar", c)
        if m:
            return m.group(1), m.group(2), c
    return None

def sections_from_cues(d):
    cues = d["cues"]
    ci = next((i for i,(t,c) in enumerate(cues) if "even as a beginner" in c), None)
    ti = next((i for i,(t,c) in enumerate(cues) if c.startswith("Play it slower or faster")), None)
    pi = next((i for i,(t,c) in enumerate(cues) if c.startswith("Play and enjoy")), None)
    start = cues[ci+1:ti] if ci is not None and ti is not None else []
    return start

def clips(d):
    ch = d["chapters"]
    ends = [ts(ch[i+1][0]) for i in range(len(ch)-1)] + [d["secs"]]
    out = []
    for (t, n), e in zip(ch, ends):
        st = ts(t)
        out.append((t, st, e, n))
    return out

FREE_LINE = '<p><strong>Free sheet music on screen</strong> &mdash; read the notes as you play along. The notes are shown on screen in the lesson (on-screen notes, not a download); the book has them on paper if you prefer.</p>\n'
FREE_A = ("No. The notes are shown on screen in every lesson, so you can read them as you play along (they are on screen, not a download). "
          "The book Easy Christmas Piano for Adults has the score on paper if you want it, in paperback and Kindle.")

def faq(d):
    nm = d["short"]
    ki = key_info(d)
    story = d["story"]
    qs = []
    easy = "Yes. This lesson is made for adults who are teaching themselves. "
    if ki:
        easy += "%s is played in %s with %s beats in a bar. " % (nm, ki[0], ki[1])
    easy += "Play it one calm phrase at a time, and slow the video with YouTube's playback speed (Settings, then Playback speed)."
    qs.append(("Is %s easy to play on piano?" % nm, easy))
    if ki:
        qs.append(("What key is %s in?" % nm,
          "In this lesson %s is in %s, with %s beats in a bar. The score is in the book Easy Christmas Piano for Adults." % (nm, ki[0], ki[1])))
    qs.append(("What is the story of %s?" % nm, story))
    qs.append(("Do I need to buy sheet music?", FREE_A))
    qs.append(("Where do I get the sheet music for %s?" % nm,
      "The score is in Dr. Maria Pisarenko's book Easy Christmas Piano for Adults, available on Amazon in paperback and Kindle. The page for this carol has a QR code that opens the play-along video."))
    qs.append(("Can I slow the lesson down?",
      "Yes. On YouTube, tap Settings, then Playback speed, and choose a slower speed. Dr. Pisarenko says in the lesson that the tempo is your choice."))
    return qs

# ---------- shell ----------
tpl = (HERE / "christmas" / "how-to-play-the-first-noel.html").read_text(encoding="utf-8")
HEAD_PRE = tpl[:tpl.index("<title>")]
BODY_START = tpl.index("<body>")
BODY_NAVHEAD = tpl[BODY_START: tpl.index('<section class="section">')]
AFTER = tpl[tpl.index("<!--opu-ages-->"):]
LOGO_BLOCK = tpl[tpl.index('<link rel="manifest"'): tpl.index('<script type="application/ld+json">')]

def jd(o): return '<script type="application/ld+json">' + json.dumps(o, indent=1, ensure_ascii=False) + "</script>\n"

def head(title, desc, url, image, ogtype, ld):
    t, dsc = esc(title), esc(desc)
    s = HEAD_PRE
    s += "<title>%s</title>\n" % t
    s += '<meta name="description" content="%s">\n' % dsc
    s += '<link rel="canonical" href="%s">\n' % url
    s += '<meta property="og:title" content="%s">\n<meta property="og:description" content="%s">\n' % (t, dsc)
    s += '<meta property="og:type" content="%s">\n<meta property="og:url" content="%s">\n' % (ogtype, url)
    s += '<meta property="og:image" content="%s">\n<meta property="og:site_name" content="Online Piano University">\n' % image
    s += '<meta name="twitter:card" content="summary_large_image">\n<meta name="twitter:title" content="%s">\n' % t
    s += '<meta name="twitter:description" content="%s">\n<meta name="twitter:image" content="%s">\n' % (dsc, image)
    s += LOGO_BLOCK + "".join(jd(o) for o in ld) + "</head>\n"
    return s

AUTHOR = {"@type":"Person","name":"Dr. Maria Pisarenko","honorificSuffix":"DMA","url":SITE+"/about.html",
          "sameAs":["https://www.mariapisarenko.com","https://www.youtube.com/@ONLINEPIANOUNIVERSITY"]}
PUBLISHER = {"@type":"Organization","name":"Online Piano University","logo":{"@type":"ImageObject","url":SITE+"/images/icon-512.png"}}

def crumbs(last_name, last_url, hub=True):
    items = [("Home", SITE+"/")]
    if last_url != SITE+"/christmas/":
        items.append(("Easy Christmas Piano Lessons", SITE+"/christmas/"))
    items.append((last_name, last_url))
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":i+1,"name":n,"item":u} for i,(n,u) in enumerate(items)]}

def page(d, all_d):
    nm = d["short"]; vid = d["vid"]; url = f"{SITE}/christmas/{d['page']}"
    ki = key_info(d)
    desc = ("Learn how to play %s on piano%s: an easy video tutorial for adult beginners with Dr. Maria Pisarenko, DMA, "
            "plus the carol's story, chapters and sheet music.") % (nm, (" in %s, %s beats in a bar" % (ki[0], ki[1])) if ki else "")
    thumb = f"https://i.ytimg.com/vi/{vid}/maxresdefault.jpg"
    video = {"@context":"https://schema.org","@type":"VideoObject","duration":d["iso"],"name":d["title_page"],
      "description":desc,"thumbnailUrl":[thumb],"uploadDate":"2026-12-17",
      "embedUrl":f"https://www.youtube.com/embed/{vid}","contentUrl":f"https://www.youtube.com/watch?v={vid}",
      "inLanguage":"en","isFamilyFriendly":True,"author":AUTHOR,"publisher":PUBLISHER,
      "hasPart":[{"@type":"Clip","name":n.split(": ",1)[-1] if False else n,"startOffset":st,"endOffset":en,
                  "url":f"https://www.youtube.com/watch?v={vid}&t={st}s"} for (t,st,en,n) in clips(d)]}
    qs = faq(d)
    faqld = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
      {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in qs]}
    bc = crumbs("How to Play %s on Piano" % nm, url)
    out = head(d["title_page"], desc, url, thumb, "video.other", [video, faqld, bc]).replace(
        '<script type="application/ld+json">{\n "@context": "https://schema.org",\n "@type": "BreadcrumbList"',
        '<script type="application/ld+json" id="crumbs">{\n "@context": "https://schema.org",\n "@type": "BreadcrumbList"')
    out += BODY_NAVHEAD
    ps = all_d.index(d)
    cues = d["cues"]
    ci = next((i for i,(t,c) in enumerate(cues) if "even as a beginner" in c), None)
    story_cues = [c for t,c in cues[:ci+1]] if ci is not None else []
    story_html = "<p>%s</p>\n" % esc(d["story"].replace("\n"," ")) + "<p>And you can play it this Christmas, even as a beginner.</p>\n"
    start = sections_from_cues(d)
    ti = next(i for i,(t,c) in enumerate(cues) if c.startswith("Play it slower or faster"))
    steps = [c for t,c in start]
    li = "".join("<li>%s</li>\n" % esc(c) for c in steps)
    tempo = " ".join(c for t,c in cues[ti:] if not c.startswith("Scan the code") and not c.startswith("Play and enjoy"))
    chap = ""
    for (t, st, en, n) in clips(d):
        chap += '<li><a href="https://www.youtube.com/watch?v=%s&amp;t=%ds" target="_blank" rel="noopener"><strong>%s</strong></a> &mdash; %s</li>\n' % (vid, st, t, esc(n))
    faqh = "".join("<h3>%s</h3>\n<p>%s</p>\n" % (esc(q), esc(a)) for q,a in qs)
    trans = "".join("<li><strong>%s</strong> &mdash; %s</li>\n" % (t, esc(c)) for t,c in [(f"{s//60}:{s%60:02d}", c) for s,c in cues])
    prev_d = all_d[ps-1] if ps > 0 else None
    next_d = all_d[ps+1] if ps < len(all_d)-1 else None
    nxt = ""
    if prev_d and prev_d["vid"]: nxt += '<li><a href="%s">Previous lesson: %s</a></li>\n' % (prev_d["page"], esc(prev_d["short"]))
    if next_d and next_d["vid"]: nxt += '<li><a href="%s">Next lesson: %s</a></li>\n' % (next_d["page"], esc(next_d["short"]))
    ec = d["ec"]
    out += '''<section class="section">
  <div class="wrap" style="max-width:760px">
    <p class="eyebrow"><a href="index.html">&larr; Easy Christmas Piano Lessons</a></p>
    <h1 style="margin-bottom:6px">%(h1)s</h1>
    <p class="sub" style="color:#5b6478;margin-top:0">A short play-along lesson%(keyline)s, with the story of the carol.<br><span style="font-size:.92em">By Dr. Maria Pisarenko, DMA &nbsp;&middot;&nbsp; %(date)s</span></p>
    <div style="position:relative;padding-bottom:56.25%%;height:0;margin:24px 0;border-radius:12px;overflow:hidden;background:#000">
      <iframe src="https://www.youtube.com/embed/%(vid)s" title="%(h1)s" loading="lazy" style="position:absolute;top:0;left:0;width:100%%;height:100%%;border:0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
    </div>
    <article class="post">
<p>I am Dr. Maria Pisarenko, a concert pianist with a Doctor of Musical Arts degree. This lesson is for adults who are teaching themselves: no teacher beside you, no rush. By the end you will be ready to play %(nm)s, and the video lets you play along with me.</p>

%(free)s
<h2>The story of %(nm)s</h2>
%(story)s
<h2>How to start</h2>
<ol>
%(li)s</ol>
<p>%(tempo)s</p>

<h2>Play along with me</h2>
<p>When you are ready, play %(nm)s with me: <a href="https://www.youtube.com/watch?v=%(pa)s" target="_blank" rel="noopener">the play-along video with the score on screen</a>.</p>

<h2>Chapters</h2>
<ul>
%(chap)s</ul>

<h2>The sheet music</h2>
<p>The score is in my book <a href="%(book)s" target="_blank" rel="noopener sponsored">Easy Christmas Piano for Adults</a> (paperback; also on <a href="%(kindle)s" target="_blank" rel="noopener sponsored">Kindle</a>), 15 favorite carols arranged for adult beginners, each with its story. The page for this carol has a QR code that opens the play-along video; you can also reach it at <a href="https://mariapisarenko.com/p/%(ec)s" target="_blank" rel="noopener">mariapisarenko.com/p/%(ec)s</a>. <em>As an Amazon Associate I earn from qualifying purchases.</em></p>

<h2>Questions about %(nm)s</h2>
%(faq)s
<h2>Lesson transcript</h2>
<ul>
%(trans)s</ul>

<h2>Keep going</h2>
<ul>
%(nxt)s<li><a href="index.html">All 15 Easy Christmas Piano lessons for adults</a></li>
<li><a href="../blog/15-christmas-carols-adult-beginner-can-play.html">15 Christmas carols an adult beginner can play</a></li>
<li><a href="https://www.youtube.com/@ONLINEPIANOUNIVERSITY/playlists" target="_blank" rel="noopener">Carol play-alongs and lessons on the Online Piano University channel</a></li>
<li><a href="../free-course.html">The free 41-lesson beginner piano course</a></li>
</ul>
    </article>
  </div>
</section>
''' % dict(h1=esc(d["title_page"]), nm=esc(nm), vid=vid, date=fmt_date(), story=story_html, free=FREE_LINE, li=li,
           tempo=esc(tempo), pa=PLAYALONG[d["code"]], chap=chap, book=BOOK, kindle=KINDLE, ec=ec,
           faq=faqh, trans=trans, nxt=nxt,
           keyline=(" in %s and %s beats in a bar" % (ki[0], ki[1])) if ki else "")
    out += AFTER
    return out

def hub(all_d):
    url = SITE + "/christmas/"
    ready = [d for d in all_d if d["vid"]]
    title = "Easy Christmas Carols on Piano for Adult Beginners (15 Lessons)"
    desc = ("Easy Christmas piano lessons for adults teaching themselves: %d carol tutorials with Dr. Maria Pisarenko, DMA, "
            "each with the carol's story, chapters, a play-along and the sheet music.") % len(ready)
    img = "https://i.ytimg.com/vi/%s/maxresdefault.jpg" % ready[0]["vid"]
    itemlist = {"@context":"https://schema.org","@type":"ItemList","name":"Easy Christmas Piano Lessons for Adults",
      "numberOfItems":len(ready),"itemListElement":[
       {"@type":"ListItem","position":i+1,"url":f"{SITE}/christmas/{d['page']}","name":d["title_page"]} for i,d in enumerate(ready)]}
    coll = {"@context":"https://schema.org","@type":"CollectionPage","name":title,"url":url,"description":desc,
            "author":AUTHOR,"publisher":PUBLISHER}
    bc = crumbs("Easy Christmas Piano Lessons", url)
    out = head(title, desc, url, img, "website", [coll, itemlist, bc]).replace(
        '<script type="application/ld+json">{\n "@context": "https://schema.org",\n "@type": "BreadcrumbList"',
        '<script type="application/ld+json" id="crumbs">{\n "@context": "https://schema.org",\n "@type": "BreadcrumbList"')
    out += BODY_NAVHEAD
    cards = ""
    for d in ready:
        cards += ('<li style="margin:0 0 22px;display:flex;gap:16px;align-items:flex-start;flex-wrap:wrap">'
          '<a href="%(page)s" style="flex:0 0 220px"><img src="https://i.ytimg.com/vi/%(vid)s/mqdefault.jpg" alt="Thumbnail of the lesson How to Play %(nm)s on Piano" width="220" height="124" loading="lazy" style="width:220px;height:auto;border-radius:8px;display:block"></a>'
          '<div style="flex:1 1 260px"><h3 style="margin:0 0 4px;font-size:1.1rem"><a href="%(page)s">How to Play %(nm)s on Piano</a></h3>'
          '<p class="muted" style="margin:0">%(line)s</p></div></li>\n') % dict(
            page=d["page"], vid=d["vid"], nm=esc(d["short"]), line=esc(short_line(d)))
    out += '''<section class="section">
  <div class="wrap" style="max-width:820px">
    <p class="eyebrow"><a href="../index.html">&larr; Home</a></p>
    <h1 style="margin-bottom:6px">Easy Christmas Carols on Piano for Adult Beginners (15 Lessons)</h1>
    <p class="sub" style="color:#5b6478;margin-top:0">%(n)d carol tutorials for adults who are teaching themselves, with Dr. Maria Pisarenko, DMA.</p>
    <article class="post">
<p>I am Dr. Maria Pisarenko, a concert pianist with a Doctor of Musical Arts degree. Each lesson below is calm and short: the story of the carol, how to start, and then a play-along. No teacher beside you is needed, and you can slow any video with YouTube&#x27;s playback speed.</p>
<p><strong>Free sheet music on screen:</strong> in every lesson the notes are shown on screen, so you can read them as you play along (on-screen notes, not a download).</p>
<p>The scores on paper are in my book <a href="%(book)s" target="_blank" rel="noopener sponsored">Easy Christmas Piano for Adults</a> (paperback; also on <a href="%(kindle)s" target="_blank" rel="noopener sponsored">Kindle</a>). <em>As an Amazon Associate I earn from qualifying purchases.</em></p>
<ul style="list-style:none;padding:0;margin:24px 0">
%(cards)s</ul>
<h2>More to explore</h2>
<ul>
<li><a href="../blog/15-christmas-carols-adult-beginner-can-play.html">15 Christmas carols an adult beginner can play</a></li>
<li><a href="../books.html">Books &amp; Gear</a></li>
<li><a href="../free-course.html">The free 41-lesson beginner piano course</a></li>
</ul>
    </article>
  </div>
</section>
''' % dict(n=len(ready), cards=cards, book=BOOK, kindle=KINDLE)
    out += AFTER
    return out

def short_line(d):
    s = d["story"].replace("\n", " ")
    first = re.split(r"(?<=[.!?])\s", s)[0]
    return first

def main():
    all_d = [parse(c) for c in ORDER]
    built = []
    for d in all_d:
        if not d["vid"]:
            continue
        target = HERE / "christmas" / d["page"]
        if d["code"] == "FN" and target.exists() and not os.environ.get("REGEN_FN"):
            continue
        target.write_text(page(d, all_d), encoding="utf-8")
        built.append(d["code"])
    (HERE / "christmas" / "index.html").write_text(hub(all_d), encoding="utf-8")
    json.dump({d["code"]: dict(page=d["page"], vid=d["vid"], title=d["title_page"], secs=d["secs"], line=short_line(d)) for d in all_d},
              open("/tmp/lesson_pages_summary.json", "w"), indent=1)
    print("built:", built)

if __name__ == "__main__":
    main()
