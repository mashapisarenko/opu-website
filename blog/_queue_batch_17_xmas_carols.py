# -*- coding: utf-8 -*-
"""Batch 17 (2026-12-05): the seven carol articles that batch 16 did not cover, so that every one of the fifteen
carols in 'Easy Christmas Piano for Adults' has an article. Two articles share a day on Dec 8, 10, 12, 14, 16, 18, 20
(the manifest allows two per day); all are out by Dec 21.
Every story fact comes from _shop/social/xmas-book-carols/_build/carols.py (the book's own story pages); nothing added.
The tips are general advice for an adult beginner and state no fact about the music beyond what the story page says.
Build:  python3 blog/_queue_batch_17_xmas_carols.py  then
        python3 blog/_make_post.py blog/_specs_batch_17_xmas_carols.json blog/_queue"""
import json, pathlib, importlib.util

HERE = pathlib.Path(__file__).resolve().parent
_sp = importlib.util.spec_from_file_location("b16", HERE / "_queue_batch_16_xmas_book.py")
b16 = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(b16)
yt, book_box, video_p, BLURB = b16.yt, b16.book_box, b16.video_p, b16.BLURB
OVERVIEW = '<p>The other carols are listed in <a href="15-christmas-carols-adult-beginner-can-play.html">15 Christmas carols an adult beginner can really play this year</a>.</p>'
S = []


def article(key, name, no, date, slug, title, seo, desc, sub, image, alt, intro, h_story, story, painting, tips, extra_play, box_lead, faq, closing=""):
    t = "".join('<p><strong>%d. %s</strong> %s</p>\n\n' % (i, h, b) for i, (h, b) in enumerate(tips, 1))
    body = ("<p>%s</p>\n\n<h2>%s</h2>\n\n%s\n\n<p>%s</p>\n\n<h2>How to play it: three tips</h2>\n\n%s"
            "<h2>Play along with the video</h2>\n\n%s\n\n<h2>The carol in the book</h2>\n\n<p>%s is No. %d in the book. %s</p>\n\n%s\n\n%s\n%s"
            % (intro, h_story, "\n\n".join("<p>%s</p>" % p for p in story), painting, t,
               video_p(key, name, extra_play), name, no, BLURB, book_box(box_lead), closing, OVERVIEW))
    S.append(dict(slug=slug, date=date, title=title, seo_title=seo, description=desc, sub=sub, image=image, image_alt=alt,
                  cta_text="Play along, with the score and a cursor on screen:", cta_href=yt(key), cta_link="Watch %s &rarr;" % name,
                  body=body.strip(), faq=faq))


article("manger", "Away in a Manger", 2, "2026-12-08", "away-in-a-manger-was-not-written-by-luther",
 "Away in a Manger Wasn&rsquo;t Written by Luther &mdash; Play It Anyway".replace("&rsquo;", "’"),
 "Away in a Manger Wasn’t Written by Luther",
 "Many people say Luther wrote Away in a Manger for his children. He did not. The real story, three tips for adult beginners and a play-along video.",
 "Many people say Martin Luther wrote it for his children. He did not. Here is where it really comes from, and how an adult beginner can play it calmly.",
 "lead-burgundy-sofa.jpg", "Dr. Maria Pisarenko, concert pianist and professor, at the piano",
 "Ask a room full of people who wrote Away in a Manger and someone will say Martin Luther. It is one of the most repeated stories about any carol, and it is not true. The real story is shorter and, I think, more interesting.",
 "An American song, not a German one",
 ["Many people say Martin Luther wrote this carol for his children. He did not. It is an American song: the words were printed in 1882 as &ldquo;Luther&rsquo;s Cradle Song,&rdquo; and the melody came from James R. Murray, in his songbook <em>Dainty Songs for Little Lads and Lasses</em>, published in 1887."],
 "The painting in my book for this carol is the Madonna Adoring the Child, attributed to Marco Basaiti, c. 1520, in the National Gallery of Art, Washington.",
 [("Make every phrase end gently.", "This is a lullaby, and its listeners were always the smallest ones. Finish each phrase a little softer than it began, and let the sound settle before the next phrase starts."),
  ("Aim for an even sound, note after note.", "A calm carol shows every uneven note. Play slowly enough that each key is pressed with the same weight, and listen for the one that sticks out."),
  ("Keep your shoulders down.", "Slow, quiet playing tempts beginners to tense up. If you notice your shoulders rising, stop and let your arms hang for a moment. There is more about this in <a href=\"why-your-hands-get-tense-at-the-piano.html\">why your hands get tense at the piano</a>.")],
 "Listen to how quietly it begins before you try it yourself.",
 "Away in a Manger, arranged for adults who are just beginning, with its true story and a painting.",
 [["Did Martin Luther write Away in a Manger?", "No. It is an American song. The words were printed in 1882 as &ldquo;Luther&rsquo;s Cradle Song,&rdquo; and James R. Murray wrote the melody for his 1887 songbook <em>Dainty Songs for Little Lads and Lasses</em>."],
  ["Is Away in a Manger easy for an adult beginner?", "It is a gentle tune, and what it asks of you is control rather than speed: a calm, even sound and phrases that end softly."]])

article("children", "O Come, Little Children", 3, "2026-12-10", "o-come-little-children-was-a-spring-song-first",
 "O Come, Little Children Was a Spring Song First — How to Play It",
 "O Come, Little Children Was a Spring Song First",
 "O Come, Little Children began in 1794 as a spring song. How it found its Christmas words around 1830, with three tips and a play-along video.",
 "It began as a song about a bright spring day. Around 1830 it found its Christmas words. Here is the story, and how an adult beginner can play it warmly.",
 "lead-pink-floor.jpg", "Dr. Maria Pisarenko at the grand piano",
 "Some carols were born at Christmas. This one was not. It spent its first years as a song about spring, and the way it changed seasons is a small story about how music travels.",
 "From a spring day to the manger",
 ["This melody was first a spring song. In 1794 the German composer Johann Abraham Peter Schulz set a poem about a bright spring day to it.",
  "Later Christoph von Schmid, a priest who wrote stories for children, wrote a poem calling children to the manger, and around 1830 someone fitted his words to Schulz&rsquo;s tune. They have not been parted since."],
 "The painting in my book for this carol is the Madonna and Child with the Infant Saint John, attributed to Fernando Y&aacute;&ntilde;ez de la Almedina, c. 1505, in the National Gallery of Art, Washington.",
 [("Begin like a voice calling.", "What I hear in it is a call, and then footsteps running toward it. Give the opening phrase the warmth of a voice calling the family in out of the cold."),
  ("Play it with a steady pulse.", "A tune that wants to run is easy to rush. Count the beats out loud for a few days; <a href=\"how-to-count-music-out-loud.html\">here is how to count music out loud</a>."),
  ("Practice in short pieces.", "Take two measures at a time. Play them slowly three times, correctly, then move on. Short, correct repetitions teach your hands faster than one long run-through full of stops.")],
 "Watch where the phrases begin and end before you play.",
 "O Come, Little Children, arranged for adults who are just beginning, with its story and a painting.",
 [["Where does O Come, Little Children come from?", "The melody was a spring song first: in 1794 Johann Abraham Peter Schulz set a poem about a bright spring day to it. Around 1830 someone fitted Christoph von Schmid&rsquo;s Christmas poem to the tune."],
  ["Who was Christoph von Schmid?", "A priest who wrote stories for children. He wrote the poem that calls children to the manger."]])

article("bells", "I Heard the Bells on Christmas Day", 6, "2026-12-12", "longfellow-civil-war-i-heard-the-bells-on-christmas-day",
 "Longfellow, the Civil War and I Heard the Bells: Play It This Christmas",
 "I Heard the Bells on Christmas Day: Longfellow’s Story",
 "Longfellow wrote I Heard the Bells during the Civil War, after years of grief. Its story, three tips for adult beginners and a play-along video.",
 "A poet in grief, a war, and bells that answer back. The story of Longfellow&rsquo;s carol, and how an adult beginner can play it.",
 "lead-seated-black.jpg", "Dr. Maria Pisarenko seated at the piano",
 "I trust a carol that admits sorrow before it rings. This one does exactly that, and the man who wrote its words was writing out of loss.",
 "A poem written in wartime",
 ["Henry Wadsworth Longfellow wrote this poem during the American Civil War, after years of grief: in 1861 his wife, Frances, died in a fire, and in 1863 their oldest son, Charles, was badly wounded in battle.",
  "In the poem hate is strong and peace seems far away, and then the bells answer that wrong will fail and right prevail. In 1872 the organist John Baptiste Calkin joined the words to this melody."],
 "The painting in my book for this carol is John Constable&rsquo;s <em>Salisbury Cathedral from the Bishop&rsquo;s Grounds</em>, c. 1825, in the Metropolitan Museum of Art.",
 [("Keep the bells in the bass steady.", "A steady pulse in the left hand is the sound of the bells. Practice it alone first, slowly, until it is even without effort."),
  ("Let the sorrow be quiet.", "The carol does not shout its grief. Play it softly and evenly, and let the change at the end of the story come through the sound, not through force."),
  ("Bring in the last chord softly.", "Like a promise kept. Hold it down, listen until it fades, and only then lift your hands. There is more about the left hand in <a href=\"the-left-hand-is-not-the-weak-hand.html\">the left hand is not the weak hand</a>.")],
 "Notice how the pulse in the bass carries the whole carol.",
 "I Heard the Bells on Christmas Day, arranged for adults who are just beginning, with its story and a painting.",
 [["Who wrote I Heard the Bells on Christmas Day?", "Henry Wadsworth Longfellow wrote the poem during the American Civil War. In 1872 the organist John Baptiste Calkin joined the words to the melody."],
  ["What was Longfellow grieving?", "In 1861 his wife, Frances, died in a fire, and in 1863 their oldest son, Charles, was badly wounded in battle."]])

article("david", "Once in Royal David's City", 5, "2026-12-14", "once-in-royal-davids-city-one-boy-sings-first",
 "Once in Royal David’s City: One Boy Sings Alone — How to Play It",
 "Once in Royal David’s City: Story and How to Play It",
 "Once in Royal David's City opens Christmas Eve at King's College, Cambridge, with one boy singing alone. Its story and three tips for adult beginners.",
 "Since 1919 a single boy chorister has sung its first verse alone at King&rsquo;s College, Cambridge. The story, and how an adult beginner can play it.",
 "lead-concert-gown.jpg", "Dr. Maria Pisarenko, concert pianist and professor, at the piano",
 "There is a moment each Christmas Eve when one child&rsquo;s voice begins a carol and everyone listens. This is that carol, and it makes a good piece for a beginner because it asks for so little and hides nothing.",
 "A carol for children, and a chorister alone",
 ["Cecil Frances Alexander wrote these words for children, and they appeared in 1848 in her <em>Hymns for Little Children</em>. A year later Henry John Gauntlett gave them this tune.",
  "Since 1919 the hymn has opened the Christmas Eve service at King&rsquo;s College, Cambridge, where a single boy chorister sings the first verse alone, without accompaniment."],
 "The painting in my book for this carol is Petrus Christus&rsquo;s <em>The Nativity</em>, c. 1450, in the National Gallery of Art, Washington.",
 [("Begin simply.", "One clear line, nothing to hide behind. Play the opening as if it were sung by one voice, plainly and in tune with itself."),
  ("Make the fuller sound wait.", "Do not arrive at the big sound early. Let the harmony ask for it, and keep everything before that quieter."),
  ("Listen to the end of every note.", "A plain tune lives or dies by how each note leaves. Hold each one for its full value and let it fade before the next. If you tend to cut notes short, <a href=\"how-to-count-music-out-loud.html\">counting out loud</a> will show you where.")],
 "Notice how plain the first phrase is, and how little it needs.",
 "Once in Royal David&rsquo;s City, arranged for adults who are just beginning, with its story and a painting.",
 [["What happens at King&rsquo;s College, Cambridge on Christmas Eve?", "Since 1919 this hymn has opened the Christmas Eve service there, and a single boy chorister sings the first verse alone, without accompaniment."],
  ["Who wrote Once in Royal David&rsquo;s City?", "Cecil Frances Alexander wrote the words for children; they appeared in 1848 in her <em>Hymns for Little Children</em>. Henry John Gauntlett gave them this tune a year later."]])

article("deck", "Deck the Halls", 10, "2026-12-16", "deck-the-halls-is-a-welsh-new-years-eve-tune",
 "Deck the Halls Is a Welsh New Year’s Eve Tune — Play It Now",
 "Deck the Halls Is a Welsh New Year’s Eve Tune",
 "Deck the Halls began as a Welsh tune called Nos Galan, printed by 1794. Its story, three tips for adult beginners and a play-along video.",
 "The tune is much older than the carol, and it is Welsh. Here is the story, and how an adult beginner can play the &ldquo;fa la la&rdquo; with a light touch.",
 "lead-pink-gown.jpg", "Dr. Maria Pisarenko, concert pianist",
 "Everyone knows the fa la las. Fewer people know that the tune under them was written for another holiday entirely, in another language.",
 "Nos Galan",
 ["The tune is much older than the carol. It is Welsh, and it was called &ldquo;Nos Galan,&rdquo; New Year&rsquo;s Eve; the earliest printing I know of is from 1794.",
  "The English words came later: in 1862 the Scottish musician Thomas Oliphant wrote them, with a cheerful &ldquo;fa la la&rdquo; refrain."],
 "The painting in my book for this carol is Adam van Breen&rsquo;s <em>Skating on the Frozen Amstel River</em>, 1611, in the National Gallery of Art, Washington.",
 [("Let the falling scales tumble lightly.", "A &ldquo;fa la la&rdquo; is joy with the words taken away. Keep your fingers close to the keys and your wrists loose, and let the notes fall lightly."),
  ("Start slower than feels necessary.", "A cheerful tune invites speed. Play it at half the speed you want, correctly, and add a little each day. A clean slow version becomes a clean fast one."),
  ("Keep the pulse even through the refrain.", "The refrain is where beginners speed up. Tap your foot, or count out loud, until the &ldquo;fa la la&rdquo; sits in the same steady beat as the rest.")],
 "Watch how the refrain is laid out on the page before you play it.",
 "Deck the Halls, arranged for adults who are just beginning, with its story and a painting.",
 [["Where does the tune of Deck the Halls come from?", "It is Welsh, and it was called &ldquo;Nos Galan,&rdquo; New Year&rsquo;s Eve. The earliest printing I know of is from 1794."],
  ["Who wrote the English words?", "In 1862 the Scottish musician Thomas Oliphant wrote them, with a cheerful &ldquo;fa la la&rdquo; refrain."]])

article("wish", "We Wish You a Merry Christmas", 11, "2026-12-18", "nobody-knows-who-wrote-we-wish-you-a-merry-christmas",
 "Nobody Knows Who Wrote We Wish You a Merry Christmas",
 "Nobody Knows Who Wrote We Wish You a Merry Christmas",
 "Everyone knows We Wish You a Merry Christmas, and its maker is lost. Its West Country story, three tips for adult beginners and a play-along video.",
 "Everyone knows this song, and its maker is lost to us. The story of the carolers at the door, and how an adult beginner can play it warmly.",
 "lead-piano-strings.jpg", "Dr. Maria Pisarenko, concert pianist and professor, at the piano",
 "It may be the most sung carol of all, and no one can tell you who wrote it. It is also a good last carol to learn before Christmas, because you can play it for the people in the room.",
 "Carolers at the door",
 ["Everyone knows this song, and its maker is lost to us. It comes from the West Country of England, where carolers sang at the door, wishing the household a merry Christmas and hoping, with a smile, for figgy pudding.",
  "It reached the wider world in 1935, when Arthur Warrell of Bristol arranged it for the University of Bristol Madrigal Singers."],
 "The painting in my book for this carol is Aert van der Neer&rsquo;s <em>Winter in Holland: Skating Scene</em>, 1645, in the National Gallery of Art, Washington.",
 [("Play it as a wish you mean.", "Here is what I wish you, as plainly as the carolers did: a merry Christmas and a happy New Year. Make the last phrase warm and certain."),
  ("Play for someone.", "A carol this familiar is made for sharing. Once you can play it through, play it for one person in the room. Playing for someone is its own skill, and it is better learned on an easy piece."),
  ("Do not stop for mistakes.", "If you slip, keep going. Carolers at a door would not stop. Learning to continue is the most useful habit a beginner can build, and I wrote about it in <a href=\"why-you-stop-every-time-you-make-a-mistake.html\">why you stop every time you make a mistake</a>.")],
 "Listen to how the last phrase is shaped.",
 "We Wish You a Merry Christmas, arranged for adults who are just beginning, with its story and a painting.",
 [["Who wrote We Wish You a Merry Christmas?", "Its maker is lost to us. It comes from the West Country of England, where carolers sang at the door."],
  ["How did it become so well known?", "It reached the wider world in 1935, when Arthur Warrell of Bristol arranged it for the University of Bristol Madrigal Singers."]])

article("faithful", "O Come, All Ye Faithful", 12, "2026-12-20", "o-come-all-ye-faithful-began-in-a-copyists-manuscripts",
 "O Come, All Ye Faithful Began in a Copyist’s Manuscripts",
 "O Come, All Ye Faithful Began in a Copyist’s Manuscripts",
 "The earliest sources of O Come, All Ye Faithful are the manuscripts of John Francis Wade, a music copyist. Its story and three tips for adult beginners.",
 "An English Catholic in exile in France copied music by hand for a living, and his manuscripts are where this hymn begins. The story, and how to play it.",
 "lead-at-the-piano.jpg", "Dr. Maria Pisarenko at the piano",
 "Some carols have a famous author. This one has a careful copyist, and I find that moving: someone whose job was to write down other people&rsquo;s music left us one of the best-loved hymns of Christmas.",
 "A copyist in exile",
 ["John Francis Wade was an English Catholic who lived in exile in France and earned his living by copying music by hand. The earliest sources of this hymn are his manuscripts, from the middle of the eighteenth century.",
  "In 1841 Frederick Oakeley translated it, and his English, in its later form, is the one most of us sing."],
 "The painting in my book for this carol is Giovanni di Paolo&rsquo;s <em>The Adoration of the Magi</em>, c. 1450, in the National Gallery of Art, Washington.",
 [("Play it steady and noble.", "A processional wants an unhurried, even tread. Choose a tempo you can keep from the first note to the last without speeding up."),
  ("Get a little warmer each time the refrain returns.", "Each &ldquo;O come, let us adore Him&rdquo; can be a little warmer than the one before. Plan the growth in advance, so that you do not arrive at the fullest sound too soon."),
  ("Practice the chord changes slowly.", "In a hymn the hands move together from chord to chord. Play just the changes, slowly, with no tune, until your hands know where they are going. Then add the melody back.")],
 "Watch how the hands move together from one chord to the next.",
 "O Come, All Ye Faithful, arranged for adults who are just beginning, with its story and a painting.",
 [["Who wrote O Come, All Ye Faithful?", "Its earliest sources are the manuscripts of John Francis Wade, an English Catholic in exile in France who copied music by hand for a living, from the middle of the eighteenth century."],
  ["Who wrote the English words?", "Frederick Oakeley translated it in 1841, and his English, in its later form, is the one most of us sing."]])

if __name__ == "__main__":
    p = HERE / "_specs_batch_17_xmas_carols.json"
    p.write_text(json.dumps(S, indent=1, ensure_ascii=False), encoding="utf-8")
    for s in S:
        print(s["date"], s["slug"], "desc", len(s["description"]), "title", len(s["seo_title"]))
