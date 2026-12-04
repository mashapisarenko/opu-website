# -*- coding: utf-8 -*-
"""Batch 16 (2026-12-04): eight articles that promote the book
'Easy Christmas Piano for Adults' (Concert Pianist Series). Queued 5-17 December 2026.
Every story fact is taken from _shop/social/xmas-book-carols/_build/carols.py (the book's own story pages);
nothing added. Links only to LIVE articles, or to the sibling articles of this batch in the
exact form <a href="slug.html">text</a> so blog/_pending_links.py parks them until published.
Build:  python3 blog/_queue_batch_16_xmas_book.py  then
        python3 blog/_make_post.py blog/_specs_batch_16_xmas_book.json blog/_queue"""
import json, pathlib

AMZ = "https://www.amazon.com/dp/B0HTW91GNG?tag=musicalgalaxi-20"
PLAYLIST = "https://www.youtube.com/playlist?list=PLXnY1gtMLZI4"
BOOK = "Easy Christmas Piano for Adults &mdash; 15 Favorite Christmas Carols with Their Stories and Paintings"
YT = {
 "silent": "4pX5Dm5cezE", "manger": "zhLvpTWdSec", "children": "zwAKGL7aacY", "noel": "mzAPZK3ykm4",
 "david": "NXjyQx5WaT8", "bells": "FQV4DqYk54Y", "holy": "psrSNPcUfsc", "jingle": "W47049C8jg8",
 "joy": "04Ue1ysIl0k", "deck": "GutvOeS1kFE", "wish": "x95klGq_InY", "faithful": "SGkeMZfOor0",
 "hark": "-7co9-thZnU", "emmanuel": "901rSUkvAmk", "coventry": "kkdsQ0iHZvY"}


def yt(k):
    return "https://youtu.be/" + YT[k]


def book_box(lead):
    return (
        '<div class="card" style="margin:26px 0;padding:20px 22px;border-left:4px solid #7a1f3d">'
        '<p style="margin:0 0 6px;font-size:.8rem;letter-spacing:.06em;text-transform:uppercase">The book</p>'
        '<h3 style="margin:0 0 8px">' + BOOK + '</h3>'
        '<p style="margin:0 0 10px">' + lead + '</p>'
        '<p style="margin:0 0 6px"><a href="' + AMZ + '" rel="sponsored nofollow noopener" target="_blank" '
        'style="display:inline-block;padding:9px 18px;background:#7a1f3d;color:#fff;border-radius:8px;'
        'font-weight:600;text-decoration:none;font-size:.95rem">Get the book on Amazon &rarr;</a></p>'
        '<p style="margin:0;font-size:.85rem;color:#5b6478">As an Amazon Associate I earn from qualifying purchases.</p>'
        '</div>')


BLURB = ("Every carol is complete and in a comfortable key, arranged so that an adult who is learning alone can "
         "sit down and play it. Beside each one you will find its story, a painting from a great museum, and a "
         "code to scan and hear it.")

LEARN_ALONE = ('<p>If you are learning alone, the free <a href="../free-course.html">41-lesson course</a> is the place '
               'to begin, and when you have a recording of a carol, <a href="../submit.html">send it to me</a> and '
               'I will tell you what I hear, at no charge.</p>')


def video_p(k, name, extra=""):
    return ('<p>I recorded a play-along video of every carol in the book, with the score on screen and a cursor '
            'that follows each note. Here is <a href="%s" target="_blank" rel="noopener">%s on YouTube</a>.%s</p>'
            % (yt(k), name, (" " + extra) if extra else ""))


S = []

# ---------------------------------------------------------------- a. pillar
carols = [
 ("silent", "Silent Night", "First sung on Christmas Eve 1818 in Oberndorf, near Salzburg, by two men and a guitar.", "silent-night-true-story-and-how-to-play-it"),
 ("manger", "Away in a Manger", "Not Luther's at all: an American song, with James R. Murray's melody of 1887.", None),
 ("children", "O Come, Little Children", "Schulz wrote it in 1794 as a spring song; around 1830 it found its Christmas words.", None),
 ("noel", "The First Noel", "Most likely from Cornwall; the words were printed in 1823 and the tune ten years later.", "the-first-noel-and-hark-the-herald-angels-sing"),
 ("david", "Once in Royal David's City", "Since 1919 it has opened Christmas Eve at King's College, Cambridge, with one boy singing alone.", None),
 ("bells", "I Heard the Bells on Christmas Day", "Longfellow wrote it during the Civil War, after years of grief; the bells answer that right will prevail.", None),
 ("holy", "O Holy Night", "Written for Midnight Mass in Roquemaure, France, in 1847; Adolphe Adam set it within days.", "o-holy-night-story-and-how-to-play-it"),
 ("jingle", "Jingle Bells", "Published in 1857 without a word about Christmas, and played in orbit by the Gemini 6 crew in 1965.", "jingle-bells-was-not-written-for-christmas"),
 ("joy", "Joy to the World", "Watts's 1719 psalm paraphrase, with a tune Lowell Mason published in 1836.", "joy-to-the-world-story-and-how-to-play-it"),
 ("deck", "Deck the Halls", "A Welsh New Year's Eve tune, &ldquo;Nos Galan,&rdquo; printed by 1794; the English words came in 1862.", None),
 ("wish", "We Wish You a Merry Christmas", "A door-to-door wish from England's West Country, arranged in Bristol in 1935.", None),
 ("faithful", "O Come, All Ye Faithful", "Its earliest sources are the manuscripts of John Francis Wade, a music copyist, from the mid-1700s.", None),
 ("hark", "Hark! The Herald Angels Sing", "Wesley's words of 1739 on a Mendelssohn tune he thought would never do for sacred words.", "the-first-noel-and-hark-the-herald-angels-sing"),
 ("emmanuel", "O Come, O Come, Emmanuel", "Its tune was a mystery until 1966, when Mary Berry found it in a fifteenth-century French manuscript.", "coventry-carol-and-o-come-o-come-emmanuel"),
 ("coventry", "Coventry Carol", "A lullaby from a sixteenth-century Coventry play, saved because it was printed in 1825.", "coventry-carol-and-o-come-o-come-emmanuel"),
]
li = []
for k, name, short, art in carols:
    more = (' <a href="%s.html">The full story &rarr;</a>' % art) if art else ""
    li.append('<li style="margin:0 0 8px"><strong><a href="%s" target="_blank" rel="noopener">%s</a></strong> &mdash; %s%s</li>'
              % (yt(k), name, short, more))

A_BODY = """
<p>A tune that everyone in the room already knows is the best motivation a beginner can have, and December hands you fifteen of them. I wrote this article to say which fifteen, what each one has behind it, and how an adult learning alone can sit down and play them this year.</p>

<p>They are the carols of my book, <em>""" + BOOK + """</em>. Each has a play-along video on YouTube, and each is linked below.</p>

<h2>Why carols suit an adult who is learning alone</h2>

<p>You already hear these melodies in your head. That is a real advantage: your ear knows where the tune is going, so your hands only have to follow. It is the reverse of learning a piece you have never heard, and it is why a carol is a kind way to begin. If something sounds wrong, you will know before anyone tells you.</p>

<p>A carol is also short and made of phrases, so you can learn it one phrase at a time. For the habits that make that work, see <a href="how-to-count-music-out-loud.html">how to count music out loud</a> and <a href="how-to-make-the-melody-sing.html">how to make the melody sing</a>.</p>

<h2>What is in the book</h2>

<p>""" + BLURB + """ It is a paperback of fifty pages, 8.5 by 11 inches, in full color, and it is listed on Amazon at $11.99.</p>

<h2>All fifteen carols, with a story each</h2>

<p>Each name opens the play-along video: the score on screen and a cursor that follows every note. Where I have written a longer article about a carol, you will find it beside the list.</p>

<ol style="padding-left:22px">
""" + "\n".join(li) + """
</ol>

<p>The whole set is also on one playlist: <a href=\"""" + PLAYLIST + """\" target="_blank" rel="noopener">Easy Christmas Piano for Adults on YouTube</a>.</p>

<h2>How I would use the book and the videos</h2>

<p><strong>1. Watch the whole video once without playing.</strong> Follow the cursor and hum the tune. You are checking that the music in your ear and the notes on the page are the same thing.</p>

<p><strong>2. Learn one phrase at a time, hands apart, then together.</strong> Play each phrase slowly enough that you never stumble. A phrase you have not stumbled on is a phrase you have learned.</p>

<p><strong>3. Play along only when you are ready.</strong> The cursor is a guide, not a race. Slow down, stop, go back. Then record yourself and listen back the next day.</p>

<h2>Which one to begin with</h2>

<p>The one you can already hear in your head the best. For many people that is Silent Night, which is also number one in the book, and I tell its story in <a href="silent-night-true-story-and-how-to-play-it.html">The True Story of Silent Night</a>.</p>

""" + book_box(BLURB) + """

""" + LEARN_ALONE + """
"""

S.append(dict(
    slug="15-christmas-carols-adult-beginner-can-play", date="2026-12-05",
    title="15 Christmas Carols an Adult Beginner Can Really Play This Year",
    seo_title="15 Christmas Carols Adult Beginners Can Really Play",
    description="Fifteen Christmas carols for adult beginners, each with its story, a painting and a play-along video, from a concert pianist's new Christmas piano book.",
    sub="Fifteen carols, each with its true story, a painting from a great museum and a play-along video with the score on screen. Here is the whole list and how to use it.",
    image="lead-at-the-piano.jpg", image_alt="Dr. Maria Pisarenko at the piano",
    cta_text="All fifteen carols on one playlist, with the score on screen:", cta_href=PLAYLIST, cta_link="Open the playlist &rarr;",
    body=A_BODY.strip(),
    faq=[["What is in Easy Christmas Piano for Adults?", "Fifteen favorite Christmas carols, each complete and in a comfortable key. Beside every carol are its story, a painting from a great museum and a code to scan and hear it. The paperback has 50 pages in full color."],
         ["Is there a video for every carol?", "Yes. Each of the fifteen carols has a play-along video on YouTube, with the score on screen and a cursor that follows every note."],
         ["Who is the book for?", "Adults who are learning alone. Every carol is arranged so that an adult can sit down and play it."]]))

# ---------------------------------------------------------------- b. Silent Night
B_BODY = """
<p>Silent Night is the carol people most often say they wish they could play. It is also one of the few whose first performance we can place on a particular night, in a particular church. Here is that story, and then how I would learn it at the keyboard if I were you.</p>

<h2>Where Silent Night was first sung</h2>

<p>It was sung for the first time on Christmas Eve 1818, in the church of St. Nicholas in Oberndorf, near Salzburg. The young assistant priest Joseph Mohr sang the tenor and played a guitar. Beside him sang the schoolmaster Franz Xaver Gruber, who had composed the melody that very day.</p>

<p>Two men and a guitar sang it first, so everything in it is small and true. I think that is worth remembering when you sit down to play it.</p>

<p>In my book the carol opens with a painting, Giorgione's <em>The Adoration of the Shepherds</em>, 1505/1510, in the National Gallery of Art, Washington.</p>

<h2>How to play it: three tips for an adult beginner</h2>

<p><strong>1. Play every note a little softer than you think it needs to be.</strong> A carol first sung by two men and a guitar does not need force at the piano. Beginners press too hard because pressing feels like control. Here, softness is the control.</p>

<p><strong>2. Learn it phrase by phrase.</strong> Do not try to play it from beginning to end on the first day. Take one phrase, play it until it is calm and even, then add the next. If you are not sure how a phrase should sound, hum it first; you already know this tune.</p>

<p><strong>3. Let the melody lead.</strong> The tune is the voice and everything else supports it. If you play the two hands equally loud, the song disappears. My article on <a href="how-to-make-the-melody-sing.html">making the melody sing</a> explains how.</p>

<h2>Play along with the video</h2>

""" + video_p("silent", "Silent Night", "Watch it once, then play one phrase at a time.") + """

<h2>The carol in the book</h2>

<p>Silent Night is No. 1 of the fifteen carols in the book. """ + BLURB + """</p>

""" + book_box("Silent Night is the first carol in the book, with its story, a painting and a code to scan and hear it.") + """

<p>If you would like to see the whole list of fifteen, I have set it out in <a href="15-christmas-carols-adult-beginner-can-play.html">15 Christmas carols an adult beginner can really play this year</a>.</p>
"""
S.append(dict(
    slug="silent-night-true-story-and-how-to-play-it", date="2026-12-06",
    title="The True Story of Silent Night — and How to Play It This Christmas",
    seo_title="The True Story of Silent Night and How to Play It",
    description="Silent Night was first sung on Christmas Eve 1818 in Oberndorf. Its story, plus three tips for an adult beginner and a play-along video.",
    sub="Silent Night was first sung by two men and a guitar on Christmas Eve 1818. Here is the story, and three tips for playing it softly and well as an adult beginner.",
    image="lead-seated-black.jpg", image_alt="Dr. Maria Pisarenko seated at the piano",
    cta_text="Play along, with the score and a cursor on screen:", cta_href=yt("silent"), cta_link="Watch Silent Night &rarr;",
    body=B_BODY.strip(),
    faq=[["Where was Silent Night first sung?", "In the church of St. Nicholas in Oberndorf, near Salzburg, on Christmas Eve 1818."],
         ["Who sang it first?", "The young assistant priest Joseph Mohr sang the tenor and played a guitar, and the schoolmaster Franz Xaver Gruber, who had composed the melody that very day, sang beside him."],
         ["Can an adult beginner play Silent Night?", "Yes. In my book it is arranged in a comfortable key for an adult who is learning alone, and there is a play-along video with the score on screen."]]))

# ---------------------------------------------------------------- c. O Holy Night
C_BODY = """
<p>O Holy Night asks more of a singer than almost any carol, and it asks something different of a pianist: patience. Here is where it came from, and how I would approach it as an adult beginner.</p>

<h2>A poem for Midnight Mass</h2>

<p>In the southern French town of Roquemaure, the priest asked a local poet, Placide Cappeau, for a poem for Midnight Mass in 1847. The composer Adolphe Adam set it to music within days, and it was first performed at that year's Midnight Mass.</p>

<p>In 1855 the American John Sullivan Dwight, an abolitionist, gave it English lyrics.</p>

<p>The painting that opens it in my book is Girolamo da Carpi's <em>The Adoration of the Shepherds</em>, c. 1535&ndash;1540, in the Metropolitan Museum of Art.</p>

<h2>How to play it: three tips</h2>

<p><strong>1. Begin very softly, and grow so slowly that no one notices the growing.</strong> This is the whole carol. The temptation is to arrive at the loud part early. Decide in advance where the music is loudest, and keep everything before it quieter than that.</p>

<p><strong>2. Count out loud.</strong> A slow carol with long notes is where beginners rush without knowing it. Count the long notes aloud for a few days and you will hear the difference. See <a href="how-to-count-music-out-loud.html">how to count music out loud</a>.</p>

<p><strong>3. Practice the big moment on its own.</strong> Take the one passage that frightens you, play it slowly ten times at the same quiet level, and only then join it to the phrase before. A frightening bar is usually only an unpracticed one.</p>

<h2>Play along with the video</h2>

""" + video_p("holy", "O Holy Night", "Watch how the cursor moves before you try it yourself.") + """

<h2>The carol in the book</h2>

<p>O Holy Night is No. 7 in the book. """ + BLURB + """</p>

""" + book_box("O Holy Night, arranged for adults who are just beginning, with its story and a painting.") + """

<p>For the other fourteen carols, see <a href="15-christmas-carols-adult-beginner-can-play.html">the full list</a>.</p>
"""
S.append(dict(
    slug="o-holy-night-story-and-how-to-play-it", date="2026-12-09",
    title="O Holy Night: Its Story and How to Play It as a Beginner",
    description="O Holy Night was written for Midnight Mass in Roquemaure in 1847. Its story, three tips for an adult beginner and a play-along video.",
    sub="A priest asked a poet for a poem for Midnight Mass in 1847, and a composer set it within days. Here is the story and how an adult beginner can play it.",
    image="lead-concert-gown.jpg", image_alt="Dr. Maria Pisarenko, concert pianist and professor, at the piano",
    cta_text="Play along, with the score and a cursor on screen:", cta_href=yt("holy"), cta_link="Watch O Holy Night &rarr;",
    body=C_BODY.strip(),
    faq=[["Who wrote O Holy Night?", "The poem was written by Placide Cappeau, a poet from Roquemaure in southern France, at the priest's request for Midnight Mass in 1847. Adolphe Adam set it to music within days."],
         ["Who wrote the English words?", "The American John Sullivan Dwight, an abolitionist, gave it English lyrics in 1855."]]))

# ---------------------------------------------------------------- d. Jingle Bells
D_BODY = """
<p>Jingle Bells is the most Christmas-sounding song in the world, and it does not mention Christmas. The story is better than the song's reputation, and the tune is one of the quickest for an adult beginner to enjoy.</p>

<h2>&ldquo;The One Horse Open Sleigh&rdquo;</h2>

<p>James Lord Pierpont published this song in Boston in September 1857 as &ldquo;The One Horse Open Sleigh,&rdquo; and it does not mention Christmas at all.</p>

<p>On December 16, 1965, the astronauts Wally Schirra and Tom Stafford, orbiting the earth in Gemini 6, played it with a tiny harmonica and a string of sleigh bells.</p>

<p>The painting in my book for this carol is Allen Tucker's <em>Madison Square, Snow</em>, 1904, in the National Gallery of Art, Washington.</p>

<h2>How to play it: three tips</h2>

<p><strong>1. Keep the repeated notes light and springy.</strong> The song is built on repeated notes, and the common fault is to press each one harder than the last. Think of tapping the key, not pushing it.</p>

<p><strong>2. Keep your wrists loose.</strong> Loose wrists are the whole trick. If your forearm tightens, stop, drop your hands into your lap for a moment, and begin again.</p>

<p><strong>3. Start slower than feels necessary, and add speed last.</strong> A fast, clean Jingle Bells is a slow, clean Jingle Bells played a little faster each day. If it falls apart at speed, you went too fast; go back one step.</p>

<h2>Play along with the video</h2>

""" + video_p("jingle", "Jingle Bells") + """

<h2>The carol in the book</h2>

<p>Jingle Bells is No. 8 in the book. """ + BLURB + """</p>

""" + book_box("Jingle Bells and fourteen more carols, each with its true story and a painting.") + """

<p>The other carols are listed in <a href="15-christmas-carols-adult-beginner-can-play.html">15 Christmas carols an adult beginner can really play this year</a>.</p>
"""
S.append(dict(
    slug="jingle-bells-was-not-written-for-christmas", date="2026-12-11",
    title="Jingle Bells Was Not Written for Christmas — Play It Anyway",
    seo_title="Jingle Bells Was Not Written for Christmas",
    description="Jingle Bells was published in 1857 without a word about Christmas, and was played in orbit in 1965. Its story and three tips for adult beginners.",
    sub="It was published in 1857 as &ldquo;The One Horse Open Sleigh&rdquo; and never mentions Christmas. A story, and three tips for playing it lightly as an adult beginner.",
    image="lead-pink-gown.jpg", image_alt="Dr. Maria Pisarenko, concert pianist",
    cta_text="Play along, with the score and a cursor on screen:", cta_href=yt("jingle"), cta_link="Watch Jingle Bells &rarr;",
    body=D_BODY.strip(),
    faq=[["Was Jingle Bells written for Christmas?", "No. James Lord Pierpont published it in Boston in September 1857 as &ldquo;The One Horse Open Sleigh,&rdquo; and it does not mention Christmas at all."],
         ["Was Jingle Bells really played in space?", "Yes. On December 16, 1965, the astronauts Wally Schirra and Tom Stafford, orbiting the earth in Gemini 6, played it with a tiny harmonica and a string of sleigh bells."]]))

# ---------------------------------------------------------------- e. Joy to the World
E_BODY = """
<p>Joy to the World begins with a whole scale falling from the top, and then goes on to be one of the best-known tunes anywhere. What it is not, to start with, is a Christmas carol. Here is how it became one, and how to play it.</p>

<h2>A psalm, and a tune credited to Handel</h2>

<p>Isaac Watts did not write a Christmas carol. In 1719 he published a paraphrase of Psalm 98, and the Christmas association came later.</p>

<p>Lowell Mason published this tune in Boston in 1836 and credited it to Handel, though no such tune has been found in Handel.</p>

<p>For this carol my book uses a painting titled <em>The Adoration of the Magi</em>, North Netherlandish, fifteenth century, in the National Gallery of Art, Washington.</p>

<h2>How to play it: three tips</h2>

<p><strong>1. Give the falling scale a wide, easy sound.</strong> The melody opens with a whole scale, falling from the top, like someone coming down a grand staircase. The descent is an arrival, not a fall. Play it evenly, with each note heard, and let the first note be the warmest.</p>

<p><strong>2. Practice the scale on its own first.</strong> Before you add the other hand, play only the falling notes, slowly, with the same finger on the same note every time. Once your fingers know the path, the rest is easier.</p>

<p><strong>3. Count it out loud, and keep one steady pulse.</strong> A bright carol invites rushing. Count a few times through, then play along with the video to check your pulse against the cursor.</p>

<h2>Play along with the video</h2>

""" + video_p("joy", "Joy to the World") + """

<h2>The carol in the book</h2>

<p>Joy to the World is No. 9 in the book. """ + BLURB + """</p>

""" + book_box("Joy to the World and fourteen more carols, arranged for adults who are learning alone.") + """

<p>See <a href="15-christmas-carols-adult-beginner-can-play.html">the complete list of the fifteen carols</a>.</p>
"""
S.append(dict(
    slug="joy-to-the-world-story-and-how-to-play-it", date="2026-12-13",
    title="Joy to the World: The Psalm Behind the Carol and How to Play It",
    seo_title="Joy to the World: Its Story and How to Play It",
    description="Joy to the World began as a paraphrase of Psalm 98 in 1719. Its story, three playing tips for adult beginners and a play-along video.",
    sub="Isaac Watts did not write a Christmas carol: he paraphrased a psalm. Here is how it became one, and how an adult beginner can play its falling scale.",
    image="lead-burgundy-sofa.jpg", image_alt="Dr. Maria Pisarenko, concert pianist and professor, at the piano",
    cta_text="Play along, with the score and a cursor on screen:", cta_href=yt("joy"), cta_link="Watch Joy to the World &rarr;",
    body=E_BODY.strip(),
    faq=[["Did Isaac Watts write Joy to the World for Christmas?", "No. In 1719 he published a paraphrase of Psalm 98, and the Christmas association came later."],
         ["Did Handel write the tune?", "Lowell Mason published the tune in Boston in 1836 and credited it to Handel, but no such tune has been found in Handel."]]))

# ---------------------------------------------------------------- f. Coventry + Emmanuel
F_BODY = """
<p>Not every carol is bright. Two of the fifteen in my book are for the quiet hours of December, when the house is still and you want music that does not hurry. Both are old, both are slow, and both are kind to a beginner because they leave room to listen.</p>

<h2>Coventry Carol</h2>

<p>This lullaby belongs to a mystery play performed in the streets of Coventry, England, in the sixteenth century. The old manuscript burned in 1879, and the carol survives because the historian Thomas Sharp had published it, with the music, in 1825.</p>

<p>In my book it is paired with Sandro Botticelli's <em>Madonna and Child with Angels</em>, 1465/1470, in the National Gallery of Art, Washington.</p>

<p><strong>How to play it.</strong> Keep the sound hushed and steady; the minor key holds grief and love in the same breath. Practice one phrase at a time at the same low, even level, and resist the urge to swell: a lullaby is not a performance.</p>

<h2>O Come, O Come, Emmanuel</h2>

<p>The words come from the seven &ldquo;O Antiphons,&rdquo; short chants sung in monasteries in the days before Christmas. John Mason Neale translated them in 1851, and in the 1850s Thomas Helmore published the tune.</p>

<p>Where the tune came from stayed a mystery until 1966, when the musicologist Mary Berry found it in a fifteenth-century French manuscript.</p>

<p>The painting in my book is Jan van Eyck's <em>The Annunciation</em>, c. 1434/1436, in the National Gallery of Art, Washington.</p>

<p><strong>How to play it.</strong> This hymn does not hurry the waiting. Take the minor melody slowly; when &ldquo;Rejoice&rdquo; comes, it is a lifting of the shoulders, not a shout. Count it out loud at first, as slow music is easy to rush: <a href="how-to-count-music-out-loud.html">here is how</a>.</p>

<h2>A tip for both</h2>

<p>With slow music, every note is exposed. Listen to the end of each note before you play the next. If two notes are joined, join them; if there is a breath between phrases, give it. <a href="how-to-make-the-melody-sing.html">Making the melody sing</a> is mostly this.</p>

<h2>Play along with the videos</h2>

<p>Each has a play-along video, with the score on screen and a cursor that follows every note: <a href="%s" target="_blank" rel="noopener">Coventry Carol</a> and <a href="%s" target="_blank" rel="noopener">O Come, O Come, Emmanuel</a>.</p>

<h2>Both carols in the book</h2>

<p>O Come, O Come, Emmanuel is No. 14 and Coventry Carol No. 15, the last in the book. """ % (yt("coventry"), yt("emmanuel")) + BLURB + """</p>

""" + book_box("Two old carols for quiet evenings, and thirteen more, each with its story and a painting.") + """

<p>The whole list is in <a href="15-christmas-carols-adult-beginner-can-play.html">15 Christmas carols an adult beginner can really play this year</a>.</p>
"""
S.append(dict(
    slug="coventry-carol-and-o-come-o-come-emmanuel", date="2026-12-17",
    title="Coventry Carol and O Come, O Come, Emmanuel: Two Old Carols for Quiet Evenings",
    seo_title="Two Old Carols for Quiet Evenings at the Piano",
    description="Coventry Carol and O Come, O Come, Emmanuel: two slow, old carols with remarkable stories, and how an adult beginner can play them.",
    sub="One survived a fire because it had been printed in 1825; the other waited until 1966 to be traced to its source. Two slow carols and how to play them.",
    image="lead-piano-strings.jpg", image_alt="Dr. Maria Pisarenko, concert pianist and professor, at the piano",
    cta_text="Play along, with the score and a cursor on screen:", cta_href=yt("emmanuel"), cta_link="Watch O Come, O Come, Emmanuel &rarr;",
    body=F_BODY.strip(),
    faq=[["Where does the Coventry Carol come from?", "It belongs to a mystery play performed in the streets of Coventry, England, in the sixteenth century. The old manuscript burned in 1879, and the carol survives because Thomas Sharp had published it, with the music, in 1825."],
         ["Where does the tune of O Come, O Come, Emmanuel come from?", "It stayed a mystery until 1966, when the musicologist Mary Berry found it in a fifteenth-century French manuscript."]]))

# ---------------------------------------------------------------- g. gift
G_BODY = """
<p>Almost everyone knows an adult who has said, more than once, &ldquo;I always wanted to play the piano.&rdquo; It might be your partner, a parent, a friend, or you. A Christmas gift can turn that sentence into a plan. Here is how I would put the gift together from three parts: an instrument, a book, and lessons.</p>

<h2>1. The instrument</h2>

<p>Nothing replaces a piano or keyboard in the house. If you are choosing one, I have set out my picks, from first step to concert gift, on one page: <a href="../shop/complete-piano-gift.html">The Complete Piano Gift: Piano, Lessons and Method Book</a>. If the person already owns a full-size keyboard or piano, you can skip this step.</p>

<h2>2. The book</h2>

<p>For someone who wants to play something they know, December is the right moment, and my Christmas book was written for it: <em>""" + BOOK + """</em>. """ + BLURB + """ Each of the fifteen carols has a play-along video on YouTube with the score on screen, so the person is never left alone with the page.</p>

<p>It is a paperback of fifty pages, 8.5 by 11 inches, in full color. Check the delivery date on Amazon before you order, so it arrives in time.</p>

""" + book_box("Fifteen carols, each with its story and a painting: a gift an adult can open and start playing from.") + """

<h2>3. The lessons</h2>

<p>The free video course is where a beginner can start, and it costs nothing. For someone who would like a teacher, I offer a gift certificate for private online lessons with me. The lessons are online, by Zoom or FaceTime, anywhere in the world, in English or Russian. The printable certificate arrives by email within 24 hours, so it works for a last-minute gift too. You can read the details on the <a href="../gift-certificate.html">gift certificate page</a>.</p>

<h2>Which one to give</h2>

<p>If you can give only one, choose by the person. Someone who has no instrument needs the instrument first. Someone who has one and has been meaning to start will enjoy the book. Someone who has the book and wants to be heard will benefit most from lessons. The three work best together, but each stands on its own.</p>

<h2>What to say when you give it</h2>

<p>Tell them it is not homework. A gift like this works when it says, &ldquo;I believe you can,&rdquo; and leaves out any suggestion of a schedule. Ten minutes at the keyboard on a quiet evening is a good start.</p>

<p>If they would like to start with carols, point them to <a href="15-christmas-carols-adult-beginner-can-play.html">the list of all fifteen</a>.</p>
"""
S.append(dict(
    slug="christmas-gift-for-an-adult-who-wants-to-play-piano", date="2026-12-07",
    title="A Christmas Gift for an Adult Who Always Wanted to Play Piano",
    seo_title="A Christmas Gift for an Adult Who Wants to Play Piano",
    description="A Christmas gift for an adult who always wanted to play piano, in three parts: an instrument, a book of carols and online lessons with a concert pianist.",
    sub="Everyone knows someone who has said, &ldquo;I always wanted to play.&rdquo; Here is how to give them a piano, a book of carols and lessons, together or one at a time.",
    image="lead-pink-floor.jpg", image_alt="Dr. Maria Pisarenko at the grand piano",
    cta_text="Lessons as a gift, by email within 24 hours:", cta_href="../gift-certificate.html", cta_link="See the gift certificates &rarr;",
    body=G_BODY.strip(),
    faq=[["Does the lesson gift certificate arrive in time for Christmas?", "The printable certificate arrives by email within 24 hours of the order, so it works as a last-minute gift."],
         ["Where are the lessons held?", "Online, by Zoom or FaceTime, anywhere in the world, in English or Russian."]]))

# ---------------------------------------------------------------- h. First Noel / Hark
H_BODY = """
<p>Two carols in my book have stories where the answer is, in part, &ldquo;we are not sure&rdquo;: one has an origin we cannot name, and the other has a tune its composer thought unsuitable. Both are loved anyway. Here are their stories and how to play them.</p>

<h2>The First Noel</h2>

<p>Who first sang The First Noel is a mystery; it most likely comes from Cornwall. Davies Gilbert, a Cornish scholar, printed the words in 1823, William Sandys printed the tune ten years later, and in 1871 John Stainer gave it the harmony most choirs use.</p>

<p>The book pairs it with Giovanni Girolamo Savoldo's <em>The Adoration of the Shepherds</em>, 1530s, in the National Gallery of Art, Washington.</p>

<p><strong>How to play it.</strong> The melody rises slowly and has all evening to do it. Play it that way, one calm phrase after another. If you rush the climb, you will have nowhere to go. Watch <a href="%s" target="_blank" rel="noopener">The First Noel on YouTube</a> to see where the cursor lingers.</p>

<h2>Hark! The Herald Angels Sing</h2>

<p>Charles Wesley wrote these words in 1739. In 1840 Felix Mendelssohn wrote a festival chorus for the four-hundredth anniversary of the printing press, and later told his English publisher that the tune would never do for sacred words. In the 1850s the English organist William Cummings fitted Wesley's words to it anyway.</p>

<p>The painting in the book is Simone Martini's <em>The Angel of the Annunciation</em>, c. 1330, in the National Gallery of Art, Washington.</p>

<p><strong>How to play it.</strong> It moves me that a composer's own doubts did not decide the matter. This carol wants ceremony and a strong, bright tone: the opening is an announcement. Play the first phrase as though you were telling the room something. Watch <a href="%s" target="_blank" rel="noopener">Hark! The Herald Angels Sing on YouTube</a> and play along once you have learned the first phrase.</p>

<h2>One tip for both</h2>

<p>Learn the first phrase until you can play it without looking at the page. In both carols the opening is the part everyone will recognize, and a confident start carries the rest. See <a href="how-to-practice-piano-a-method-not-more-minutes.html">how to practice with a method rather than more minutes</a>.</p>

<h2>Both carols in the book</h2>

<p>The First Noel is No. 4 and Hark! The Herald Angels Sing is No. 13. """ % (yt("noel"), yt("hark")) + BLURB + """</p>

""" + book_box("Two carols with open questions in their stories, and thirteen more, each with a painting.") + """

<p>The whole list is in <a href="15-christmas-carols-adult-beginner-can-play.html">15 Christmas carols an adult beginner can really play this year</a>.</p>
"""
S.append(dict(
    slug="the-first-noel-and-hark-the-herald-angels-sing", date="2026-12-15",
    title="The First Noel and Hark! The Herald Angels Sing: Their Stories",
    seo_title="The First Noel and Hark! The Herald Angels Sing",
    description="The First Noel's first singers are unknown; Mendelssohn thought the Hark! tune would never do for sacred words. Both stories and how to play each.",
    sub="One carol has an unknown origin, the other has a tune its composer thought would never do. Their stories, and how an adult beginner can play both.",
    image="lead-at-the-piano.jpg", image_alt="Dr. Maria Pisarenko at the piano",
    cta_text="Play along, with the score and a cursor on screen:", cta_href=yt("hark"), cta_link="Watch Hark! The Herald Angels Sing &rarr;",
    body=H_BODY.strip(),
    faq=[["Where does The First Noel come from?", "Who first sang it is a mystery; it most likely comes from Cornwall. Davies Gilbert printed the words in 1823 and William Sandys printed the tune ten years later."],
         ["What did Mendelssohn think of the Hark! tune?", "In 1840 he wrote it for a festival chorus for the four-hundredth anniversary of the printing press, and later told his English publisher that the tune would never do for sacred words. In the 1850s William Cummings fitted Wesley's words to it anyway."]]))

if __name__ == "__main__":
    p = pathlib.Path(__file__).resolve().parent / "_specs_batch_16_xmas_book.json"
    p.write_text(json.dumps(S, indent=1, ensure_ascii=False), encoding="utf-8")
    for s in S:
        print(s["date"], s["slug"], "desc", len(s["description"]), "title", len(s.get("seo_title", s["title"])))
