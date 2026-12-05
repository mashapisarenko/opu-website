# -*- coding: utf-8 -*-
"""'Read next' - internal links between articles.

Why this exists: on 2026-09-17 an audit found that not one of the fourteen live
articles linked to any other article. Every one of them was a dead end for a reader
and an orphan for a search engine. Internal linking between related pages is one of
the few on-site things that measurably moves ranking, and it was entirely absent.

The map is hand-made, not computed from keywords: each article points at the three
a real reader would want next. TITLES are pulled live from the files and the queue
manifest, so a title can never go stale here.

Run:  python3 blog/_related.py          (from opu-website/)
"""
import json, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
QUEUE = HERE / "_queue"

RELATED = {
 # --- added 2026-12-05: batch 17, the seven remaining carols, two a day with the seasonal articles, 8-20 Dec ---
 "away-in-a-manger-was-not-written-by-luther": ["15-christmas-carols-adult-beginner-can-play", "o-come-little-children-was-a-spring-song-first", "why-your-hands-get-tense-at-the-piano"],
 "o-come-little-children-was-a-spring-song-first": ["15-christmas-carols-adult-beginner-can-play", "longfellow-civil-war-i-heard-the-bells-on-christmas-day", "how-to-count-music-out-loud"],
 "longfellow-civil-war-i-heard-the-bells-on-christmas-day": ["15-christmas-carols-adult-beginner-can-play", "once-in-royal-davids-city-one-boy-sings-first", "the-left-hand-is-not-the-weak-hand"],
 "once-in-royal-davids-city-one-boy-sings-first": ["15-christmas-carols-adult-beginner-can-play", "deck-the-halls-is-a-welsh-new-years-eve-tune", "how-to-make-the-melody-sing"],
 "deck-the-halls-is-a-welsh-new-years-eve-tune": ["15-christmas-carols-adult-beginner-can-play", "nobody-knows-who-wrote-we-wish-you-a-merry-christmas", "how-to-practice-slowly"],
 "nobody-knows-who-wrote-we-wish-you-a-merry-christmas": ["15-christmas-carols-adult-beginner-can-play", "o-come-all-ye-faithful-began-in-a-copyists-manuscripts", "why-you-stop-every-time-you-make-a-mistake"],
 "o-come-all-ye-faithful-began-in-a-copyists-manuscripts": ["15-christmas-carols-adult-beginner-can-play", "away-in-a-manger-was-not-written-by-luther", "how-to-count-music-out-loud"],
 # --- added 2026-12-04: the Christmas book series, 5-17 Dec ---
 "15-christmas-carols-adult-beginner-can-play": ["silent-night-true-story-and-how-to-play-it", "christmas-gift-for-an-adult-who-wants-to-play-piano", "how-to-count-music-out-loud"],
 "silent-night-true-story-and-how-to-play-it": ["15-christmas-carols-adult-beginner-can-play", "how-to-make-the-melody-sing", "o-holy-night-story-and-how-to-play-it"],
 "christmas-gift-for-an-adult-who-wants-to-play-piano": ["15-christmas-carols-adult-beginner-can-play", "gifts-for-adult-piano-beginners", "choosing-your-first-piano-piece"],
 "o-holy-night-story-and-how-to-play-it": ["15-christmas-carols-adult-beginner-can-play", "how-to-count-music-out-loud", "silent-night-true-story-and-how-to-play-it"],
 "jingle-bells-was-not-written-for-christmas": ["15-christmas-carols-adult-beginner-can-play", "easy-christmas-carols-for-adult-beginners", "how-to-count-music-out-loud"],
 "joy-to-the-world-story-and-how-to-play-it": ["15-christmas-carols-adult-beginner-can-play", "how-to-make-the-melody-sing", "the-first-noel-and-hark-the-herald-angels-sing"],
 "the-first-noel-and-hark-the-herald-angels-sing": ["15-christmas-carols-adult-beginner-can-play", "joy-to-the-world-story-and-how-to-play-it", "choosing-your-first-piano-piece"],
 "coventry-carol-and-o-come-o-come-emmanuel": ["15-christmas-carols-adult-beginner-can-play", "how-to-make-the-melody-sing", "christmas-eve-at-the-piano"],
 # --- added 2026-10-15: The Pianist, 21 Nov - 28 Jan ---
 "chopin-sonata-no-2-what-to-listen-for": ["what-playing-musically-actually-means", "how-to-make-the-melody-sing", "what-happens-in-a-solo-recital"],
 "brahms-rhapsodies-op-79-for-the-listener": ["what-playing-musically-actually-means", "how-to-practice-slowly", "rachmaninoff-and-the-adult-hand"],
 "beethoven-sonata-op-90-two-movements": ["how-to-make-the-melody-sing", "what-playing-musically-actually-means", "russian-school-vs-american-piano-method"],
 "gratitude-and-the-teachers-who-pass-music-on": ["tatiana-nikolayeva-the-teacher-who-heard-me-play", "alexander-goldenweiser-from-liszt-to-your-piano", "who-taught-the-person-teaching-you"],
 "bach-toccata-in-e-minor-listening-guide": ["tatiana-nikolayeva-the-teacher-who-heard-me-play", "how-to-practice-slowly", "what-playing-musically-actually-means"],
 "scriabin-two-poems-op-32": ["when-should-you-start-using-the-piano-pedal", "how-to-make-the-melody-sing", "rachmaninoff-and-the-adult-hand"],
 "schumann-intermezzi-op-4": ["what-playing-musically-actually-means", "how-to-memorize-a-piece-of-music", "how-to-make-the-melody-sing"],
 "mozart-concerto-no-21-andante": ["how-to-make-the-melody-sing", "playing-a-concerto-with-an-orchestra", "the-silence-before-the-first-chord"],
 "grieg-piano-concerto-opening": ["playing-a-concerto-with-an-orchestra", "the-silence-before-the-first-chord", "playing-piano-for-other-people"],
 "beethoven-choral-fantasy-piano-choir-orchestra": ["playing-a-concerto-with-an-orchestra", "what-happens-in-a-solo-recital", "the-silence-before-the-first-chord"],
 "tchaikovsky-the-seasons-december": ["what-playing-musically-actually-means", "choosing-your-first-piano-piece", "easy-christmas-carols-for-adult-beginners"],
 "the-nutcracker-at-the-piano": ["easy-christmas-carols-for-adult-beginners", "choosing-your-first-piano-piece", "practicing-piano-over-the-holidays"],
 "the-week-before-a-recital": ["what-happens-in-a-solo-recital", "playing-piano-for-other-people", "how-to-practice-slowly"],
 "when-memory-slips-on-stage": ["how-to-memorize-a-piece-of-music", "playing-piano-for-other-people", "what-happens-in-a-solo-recital"],
 "clair-de-lune-what-makes-it-hard": ["how-to-make-the-melody-sing", "when-should-you-start-using-the-piano-pedal", "choosing-your-first-piano-piece"],
 "what-happens-when-you-press-a-piano-key": ["how-to-make-the-melody-sing", "when-should-you-start-using-the-piano-pedal", "what-playing-musically-actually-means"],
 "schubert-impromptus-for-the-listener": ["how-to-make-the-melody-sing", "what-playing-musically-actually-means", "how-to-practice-slowly"],
 "christmas-in-the-russian-piano-repertoire": ["easy-christmas-carols-for-adult-beginners", "russian-school-vs-american-piano-method", "rachmaninoff-and-the-adult-hand"],
 "rachmaninoff-preludes-for-the-listener": ["rachmaninoff-and-the-adult-hand", "how-to-make-the-melody-sing", "what-playing-musically-actually-means"],
 "christmas-eve-at-the-piano": ["easy-christmas-carols-for-adult-beginners", "playing-piano-for-other-people", "practicing-piano-over-the-holidays"],
 "a-holiday-listening-list-ten-piano-pieces": ["how-to-make-the-melody-sing", "what-playing-musically-actually-means", "choosing-your-first-piano-piece"],
 "looking-back-on-a-year-of-practice": ["how-to-tell-if-you-are-actually-improving", "piano-goals-for-the-new-year-that-you-will-keep", "what-the-first-year-of-piano-actually-looks-like"],
 "how-to-listen-to-a-piano-recital": ["what-happens-in-a-solo-recital", "the-silence-before-the-first-chord", "what-playing-musically-actually-means"],
 "music-for-the-last-night-of-the-year": ["playing-piano-for-other-people", "choosing-your-first-piano-piece", "piano-goals-for-the-new-year-that-you-will-keep"],
 "haydn-the-composer-adults-overlook": ["choosing-your-first-piano-piece", "how-to-practice-slowly", "what-playing-musically-actually-means"],
 "the-singing-tone-of-the-russian-school": ["how-to-make-the-melody-sing", "russian-school-vs-american-piano-method", "alexander-goldenweiser-from-liszt-to-your-piano"],
 "glinka-and-the-beginning-of-russian-piano-music": ["russian-school-vs-american-piano-method", "inside-a-central-music-school-for-gifted-children", "leonid-nikolayev-the-teacher-of-yudina-and-shostakovich"],
 "russian-orthodox-christmas-music": ["russian-school-vs-american-piano-method", "how-to-make-the-melody-sing", "what-playing-musically-actually-means"],
 "tchaikovsky-childrens-album-for-adults": ["choosing-your-first-piano-piece", "how-to-make-the-melody-sing", "what-the-first-year-of-piano-actually-looks-like"],
 "kabalevsky-pieces-for-beginners": ["choosing-your-first-piano-piece", "inside-a-central-music-school-for-gifted-children", "how-to-practice-slowly"],
 "prokofiev-music-for-children-op-65": ["how-to-practice-slowly", "choosing-your-first-piano-piece", "what-playing-musically-actually-means"],
 "shostakovich-childrens-notebook": ["choosing-your-first-piano-piece", "what-playing-musically-actually-means", "how-to-practice-slowly"],
 "franz-liszt-as-a-teacher": ["alexander-siloti-the-pupil-of-liszt-who-taught-rachmaninoff", "alexander-goldenweiser-from-liszt-to-your-piano", "who-taught-the-person-teaching-you"],
 "caring-for-your-hands-as-a-pianist": ["does-piano-playing-hurt-hands", "why-your-hands-get-tense-at-the-piano", "how-to-practice-slowly"],
 "mozart-sonatas-for-the-returning-adult": ["how-to-make-the-melody-sing", "what-the-metronome-is-actually-for", "choosing-your-first-piano-piece"],
 "playing-for-a-small-audience-at-home": ["piano-duets-for-adult-beginners", "playing-piano-for-other-people", "what-happens-in-a-solo-recital", "choosing-your-first-piano-piece"],
 "chamber-music-playing-with-strings": ["playing-a-concerto-with-an-orchestra", "how-to-make-the-melody-sing", "what-playing-musically-actually-means"],
 "accompanying-a-choir": ["playing-piano-for-other-people", "how-to-make-the-melody-sing", "what-the-metronome-is-actually-for"],
 "practicing-with-a-recording": ["how-to-practice-slowly", "what-playing-musically-actually-means", "what-the-metronome-is-actually-for"],
 "chopin-nocturnes-for-the-listener": ["how-to-make-the-melody-sing", "what-playing-musically-actually-means", "how-to-practice-slowly"],
 # --- added 2026-10-13: story and lineage queue ---
 "a-girl-from-siberia-and-the-piano": ["inside-a-central-music-school-for-gifted-children", "from-moscow-to-america-a-pianists-second-education", "why-i-teach-adults"],
 "alexander-goldenweiser-from-liszt-to-your-piano": ["alexander-siloti-the-pupil-of-liszt-who-taught-rachmaninoff", "tatiana-nikolayeva-the-teacher-who-heard-me-play", "who-taught-the-person-teaching-you"],
 "alexander-siloti-the-pupil-of-liszt-who-taught-rachmaninoff": ["alexander-goldenweiser-from-liszt-to-your-piano", "rachmaninoff-and-the-adult-hand", "who-taught-the-person-teaching-you"],
 "from-moscow-to-america-a-pianists-second-education": ["a-girl-from-siberia-and-the-piano", "russian-school-vs-american-piano-method", "why-i-teach-adults"],
 "inside-a-central-music-school-for-gifted-children": ["a-girl-from-siberia-and-the-piano", "tatiana-nikolayeva-the-teacher-who-heard-me-play", "what-european-music-schools-teach-that-american-adults-missed"],
 "leonid-nikolayev-the-teacher-of-yudina-and-shostakovich": ["maria-yudina-the-uncompromising-pianist", "the-gnessin-academy-and-the-teachers-who-shaped-me", "who-taught-the-person-teaching-you"],
 "maria-yudina-the-uncompromising-pianist": ["leonid-nikolayev-the-teacher-of-yudina-and-shostakovich", "the-gnessin-academy-and-the-teachers-who-shaped-me", "who-taught-the-person-teaching-you"],
 "playing-a-concerto-with-an-orchestra": ["what-happens-in-a-solo-recital", "the-silence-before-the-first-chord", "what-a-piano-competition-teaches-you"],
 "rachmaninoff-and-the-adult-hand": ["alexander-siloti-the-pupil-of-liszt-who-taught-rachmaninoff", "piano-hand-position-curved-fingers", "why-your-hands-get-tense-at-the-piano"],
 "tatiana-nikolayeva-the-teacher-who-heard-me-play": ["alexander-goldenweiser-from-liszt-to-your-piano", "inside-a-central-music-school-for-gifted-children", "who-taught-the-person-teaching-you"],
 "the-gnessin-academy-and-the-teachers-who-shaped-me": ["maria-yudina-the-uncompromising-pianist", "leonid-nikolayev-the-teacher-of-yudina-and-shostakovich", "from-moscow-to-america-a-pianists-second-education"],
 "the-silence-before-the-first-chord": ["what-happens-in-a-solo-recital", "playing-a-concerto-with-an-orchestra", "playing-piano-for-other-people"],
 "what-a-piano-competition-teaches-you": ["playing-a-concerto-with-an-orchestra", "what-happens-in-a-solo-recital", "a-girl-from-siberia-and-the-piano"],
 "what-happens-in-a-solo-recital": ["the-silence-before-the-first-chord", "playing-a-concerto-with-an-orchestra", "playing-piano-for-other-people"],
 "who-taught-the-person-teaching-you": ["the-gnessin-academy-and-the-teachers-who-shaped-me", "alexander-goldenweiser-from-liszt-to-your-piano", "russian-school-vs-american-piano-method", "a-girl-from-siberia-and-the-piano"],
 "why-i-teach-adults": ["is-it-too-late-to-learn-piano-at-40-50-60", "from-moscow-to-america-a-pianists-second-education", "returning-to-piano-as-an-adult"],
 # --- added 2026-10-13: one article per decade ---
 "learning-piano-at-50": ["empty-nest-hobby-piano", "is-it-too-late-to-learn-piano-at-40-50-60", "how-to-practice-piano-a-method-not-more-minutes", "piano-bench-height-posture"],
 "learning-piano-in-your-30s": ["piano-for-stress-relief", "practicing-piano-when-you-have-no-time", "how-long-to-practice-piano-each-day", "why-adult-beginners-quit-piano"],
 "learning-piano-in-retirement": ["piano-duets-for-adult-beginners", "is-it-too-late-to-learn-piano-at-40-50-60", "piano-bench-height-posture", "digital-piano-vs-acoustic-beginner"],
 "learning-piano-in-your-20s": ["piano-apps-vs-a-real-teacher", "learning-piano-without-a-teacher", "piano-hand-position-curved-fingers", "how-to-read-piano-notes-grand-staff"],
 "starting-piano-again-at-40": ["embarrassed-to-be-an-adult-piano-beginner", "returning-to-piano-as-an-adult", "why-adult-beginners-quit-piano", "is-it-too-late-to-learn-piano-at-40-50-60"],
 "piano-for-seniors-keyboard-light-music": ["learning-piano-after-70", "digital-piano-vs-acoustic-beginner", "does-piano-playing-hurt-hands"],
 # --- added 2026-09-22: the December queue ---
 "what-sharps-and-flats-actually-do": ["why-you-still-cannot-read-music-fluently", "how-to-read-the-grand-staff", "what-the-treble-clef-means", "what-is-a-key-signature"],
 "why-chord-changes-feel-impossible": ["why-your-hands-will-not-do-two-things-at-once", "how-to-practice-a-piece-you-cannot-play-yet", "why-piano-fingering-numbers-matter", "arpeggios-for-beginners"],
 "what-the-metronome-is-actually-for": ["why-count-out-loud-piano", "what-the-time-signature-tells-you", "how-to-practice-piano-a-method-not-more-minutes", "tempo-markings-explained"],
 "how-to-memorize-a-piece-of-music": ["how-to-practice-a-piece-you-cannot-play-yet", "playing-piano-for-other-people", "choosing-your-first-piano-piece"],
 "why-you-stop-every-time-you-make-a-mistake": ["how-to-practice-a-piece-you-cannot-play-yet", "playing-piano-for-other-people", "how-to-practice-piano-a-method-not-more-minutes", "repeat-signs-and-road-map"],
 "easy-christmas-carols-for-adult-beginners": ["choosing-your-first-piano-piece", "how-to-make-the-melody-sing", "practicing-piano-over-the-holidays"],
 "how-to-tell-if-you-are-actually-improving": ["piano-plateau-month-four", "how-long-to-learn-piano-adult", "why-adult-beginners-quit-piano"],
 "what-a-piano-teacher-hears-that-you-do-not": ["right-notes-still-sounds-wrong", "what-playing-musically-actually-means", "how-to-choose-a-piano-teacher"],
 "you-got-a-keyboard-now-what": ["what-piano-or-keyboard-should-i-buy-to-start", "piano-bench-height-posture", "how-many-keys-do-i-need-piano"],
 "piano-goals-for-the-new-year-that-you-will-keep": ["how-long-to-learn-piano-adult", "practicing-piano-when-you-have-no-time", "why-adult-beginners-quit-piano", "learn-piano-in-2027-what-you-need-to-start"],
 # --- added 2026-11-20: New Year 2027 buyer article (dated 2026-12-26; live targets only) ---
 "learn-piano-in-2027-what-you-need-to-start": ["how-long-to-practice-piano-each-day", "is-it-too-late-to-learn-piano-at-40-50-60", "digital-piano-vs-acoustic-beginner"],
 "what-the-first-year-of-piano-actually-looks-like": ["how-long-to-learn-piano-adult", "piano-plateau-month-four", "run-your-own-piano-lesson"],
 # --- added 2026-09-21: the November queue and the two December articles ---
 "why-your-hands-will-not-do-two-things-at-once": ["how-to-practice-a-piece-you-cannot-play-yet", "why-count-out-loud-piano", "the-left-hand-is-not-the-weak-hand"],
 "why-you-still-cannot-read-music-fluently": ["how-to-read-the-grand-staff", "reading-music-or-playing-by-ear", "why-piano-fingering-numbers-matter", "how-to-start-sight-reading"],
 "why-piano-fingering-numbers-matter": ["should-adults-learn-scales", "how-to-practice-a-piece-you-cannot-play-yet", "piano-hand-position-curved-fingers"],
 "when-should-you-start-using-the-piano-pedal": ["what-playing-musically-actually-means", "how-to-make-the-melody-sing", "right-notes-still-sounds-wrong"],
 "why-count-out-loud-piano": ["what-the-time-signature-tells-you", "right-notes-still-sounds-wrong", "how-to-practice-a-piece-you-cannot-play-yet"],
 "what-playing-musically-actually-means": ["how-to-make-the-melody-sing", "right-notes-still-sounds-wrong", "when-should-you-start-using-the-piano-pedal", "piano-dynamics-markings-explained"],
 "the-left-hand-is-not-the-weak-hand": ["how-to-read-the-bass-clef", "why-your-hands-will-not-do-two-things-at-once", "should-adults-learn-scales"],
 "how-to-read-the-grand-staff": ["how-to-read-the-bass-clef", "why-you-still-cannot-read-music-fluently", "the-left-hand-is-not-the-weak-hand", "reading-ledger-lines"],
 "what-the-time-signature-tells-you": ["why-count-out-loud-piano", "how-to-read-sheet-music-treble-clef-rhythm", "right-notes-still-sounds-wrong"],
 "practicing-piano-over-the-holidays": ["practicing-piano-when-you-have-no-time", "piano-plateau-month-four", "why-adult-beginners-quit-piano"],
 "should-adults-learn-scales": ["why-piano-fingering-numbers-matter", "the-left-hand-is-not-the-weak-hand", "how-to-practice-a-piece-you-cannot-play-yet", "why-you-cannot-play-fast"],
 "how-to-make-the-melody-sing": ["when-should-you-start-using-the-piano-pedal", "what-playing-musically-actually-means", "right-notes-still-sounds-wrong"],
 "what-piano-or-keyboard-should-i-buy-to-start": ["how-many-keys-do-i-need-piano", "digital-piano-vs-acoustic-beginner", "piano-bench-height-posture"],
 "how-to-practice-a-piece-you-cannot-play-yet": ["practicing-piano-when-you-have-no-time", "choosing-your-first-piano-piece", "why-count-out-loud-piano", "how-to-practice-slowly"],
 # --- reading music ---
 "how-to-read-sheet-music-treble-clef-rhythm": ["what-the-treble-clef-means", "how-to-read-piano-notes-grand-staff", "how-to-count-music-out-loud"],
 "what-the-treble-clef-means": ["how-to-read-piano-notes-grand-staff", "how-to-read-the-bass-clef", "how-to-read-sheet-music-treble-clef-rhythm"],
 "how-to-read-piano-notes-grand-staff": ["how-to-read-the-bass-clef", "what-the-treble-clef-means", "how-to-find-any-note-on-the-piano"],
 "how-to-read-the-bass-clef": ["how-to-read-piano-notes-grand-staff", "what-the-treble-clef-means", "reading-music-or-playing-by-ear"],
 "how-to-count-music-out-loud": ["how-to-read-sheet-music-treble-clef-rhythm", "right-notes-still-sounds-wrong", "how-to-practice-piano-a-method-not-more-minutes"],
 "how-to-find-any-note-on-the-piano": ["how-to-read-piano-notes-grand-staff", "piano-hand-position-curved-fingers", "how-to-read-sheet-music-treble-clef-rhythm"],
 "reading-music-or-playing-by-ear": ["what-european-music-schools-teach-that-american-adults-missed", "how-to-read-sheet-music-treble-clef-rhythm", "russian-school-vs-american-piano-method"],
 # --- the body ---
 "piano-hand-position-curved-fingers": ["why-your-hands-get-tense-at-the-piano", "piano-wrist-position-adults", "piano-bench-height-posture"],
 "why-your-hands-get-tense-at-the-piano": ["why-your-hands-will-not-do-two-things-at-once", "piano-wrist-position-adults", "does-piano-playing-hurt-hands", "piano-hand-position-curved-fingers", "five-minute-piano-warm-up"],
 "piano-wrist-position-adults": ["piano-hand-position-curved-fingers", "why-your-hands-get-tense-at-the-piano", "piano-bench-height-posture"],
 "piano-bench-height-posture": ["piano-wrist-position-adults", "piano-hand-position-curved-fingers", "why-your-hands-get-tense-at-the-piano"],
 "does-piano-playing-hurt-hands": ["learning-piano-with-arthritis", "why-your-hands-get-tense-at-the-piano", "piano-wrist-position-adults", "piano-bench-height-posture", "finger-independence-exercises"],
 # --- practice ---
 "how-to-practice-piano-a-method-not-more-minutes": ["80-20-rule-for-piano-practice", "practicing-piano-when-you-have-no-time", "practicing-piano-in-an-apartment", "how-long-to-practice-piano-each-day", "run-your-own-piano-lesson"],
 "how-long-to-practice-piano-each-day": ["80-20-rule-for-piano-practice", "how-to-practice-piano-a-method-not-more-minutes", "why-adult-beginners-quit-piano", "practicing-piano-when-you-have-no-time", "piano-plateau-month-four"],
 "practicing-piano-when-you-have-no-time": ["piano-as-a-hobby-for-burnout", "how-to-practice-piano-a-method-not-more-minutes", "how-long-to-practice-piano-each-day", "run-your-own-piano-lesson"],
 "run-your-own-piano-lesson": ["learning-piano-without-a-teacher", "how-to-practice-piano-a-method-not-more-minutes", "how-to-choose-a-piano-teacher"],
 "piano-plateau-month-four": ["why-adult-beginners-quit-piano", "how-long-to-learn-piano-adult", "how-to-practice-piano-a-method-not-more-minutes", "when-to-move-on-from-a-piece"],
 # --- the adult learner ---
 "is-it-too-late-to-learn-piano-at-40-50-60": ["first-piano-chords-for-beginners", "piano-and-the-aging-brain", "why-adults-learn-piano-your-reason-matters", "why-adult-beginners-quit-piano", "learning-piano-after-70", "adults-learn-piano-differently"],
 "learning-piano-after-70": ["learning-piano-with-arthritis", "is-it-too-late-to-learn-piano-at-40-50-60", "adults-learn-piano-differently", "does-piano-playing-hurt-hands"],
 "adults-learn-piano-differently": ["embarrassed-to-be-an-adult-piano-beginner", "is-it-too-late-to-learn-piano-at-40-50-60", "what-european-music-schools-teach-that-american-adults-missed", "learning-piano-without-a-teacher"],
 "why-adults-learn-piano-your-reason-matters": ["piano-and-the-aging-brain", "is-it-too-late-to-learn-piano-at-40-50-60", "returning-to-piano-as-an-adult", "how-to-practice-piano-a-method-not-more-minutes"],
 "returning-to-piano-as-an-adult": ["why-adults-learn-piano-your-reason-matters", "adults-learn-piano-differently", "piano-plateau-month-four"],
 "why-adult-beginners-quit-piano": ["piano-plateau-month-four", "practicing-piano-when-you-have-no-time", "how-long-to-learn-piano-adult", "practicing-on-days-you-do-not-feel-like-it"],
 "how-long-to-learn-piano-adult": ["piano-plateau-month-four", "choosing-your-first-piano-piece", "how-to-practice-piano-a-method-not-more-minutes", "why-adult-beginners-quit-piano"],
 "playing-piano-for-other-people": ["piano-duets-for-adult-beginners", "piano-plateau-month-four", "why-your-hands-get-tense-at-the-piano", "how-to-practice-piano-a-method-not-more-minutes"],
 "practicing-piano-in-an-apartment": ["practicing-piano-when-you-have-no-time", "digital-piano-vs-acoustic-beginner", "how-to-practice-piano-a-method-not-more-minutes"],
 "choosing-your-first-piano-piece": ["first-piano-chords-for-beginners", "how-long-to-learn-piano-adult", "right-notes-still-sounds-wrong", "how-to-practice-piano-a-method-not-more-minutes"],
 # --- teaching, method, gear ---
 "learning-piano-without-a-teacher": ["piano-apps-vs-a-real-teacher", "run-your-own-piano-lesson", "how-to-choose-a-piano-teacher", "right-notes-still-sounds-wrong"],
 "how-to-choose-a-piano-teacher": ["online-piano-lessons-vs-in-person", "learning-piano-without-a-teacher", "run-your-own-piano-lesson", "russian-school-vs-american-piano-method"],
 "russian-school-vs-american-piano-method": ["piano-method-book-for-adult-beginners", "who-taught-the-person-teaching-you", "what-european-music-schools-teach-that-american-adults-missed", "right-notes-still-sounds-wrong", "reading-music-or-playing-by-ear"],
 "what-european-music-schools-teach-that-american-adults-missed": ["russian-school-vs-american-piano-method", "reading-music-or-playing-by-ear", "adults-learn-piano-differently"],
 "right-notes-still-sounds-wrong": ["the-silence-before-the-first-chord", "russian-school-vs-american-piano-method", "choosing-your-first-piano-piece", "how-to-count-music-out-loud", "why-your-hands-get-tense-at-the-piano"],
 "digital-piano-vs-acoustic-beginner": ["how-many-keys-do-i-need-piano", "practicing-piano-in-an-apartment", "piano-bench-height-posture", "is-it-too-late-to-learn-piano-at-40-50-60"],
 "how-many-keys-do-i-need-piano": ["digital-piano-vs-acoustic-beginner", "piano-bench-height-posture", "how-to-find-any-note-on-the-piano"],

 # --- added 2026-09-24: the January 2027 queue ---
 "practicing-on-days-you-do-not-feel-like-it": ["why-adult-beginners-quit-piano", "practicing-piano-when-you-have-no-time", "how-long-to-practice-piano-each-day"],
 "how-to-practice-slowly": ["why-your-hands-will-not-do-two-things-at-once", "how-to-practice-a-piece-you-cannot-play-yet", "why-you-cannot-play-fast", "how-to-practice-piano-a-method-not-more-minutes"],
 "piano-dynamics-markings-explained": ["what-playing-musically-actually-means", "how-to-make-the-melody-sing", "right-notes-still-sounds-wrong"],
 "how-to-start-sight-reading": ["why-you-still-cannot-read-music-fluently", "reading-ledger-lines", "how-to-read-the-grand-staff"],
 "what-is-a-key-signature": ["what-sharps-and-flats-actually-do", "should-adults-learn-scales", "how-to-read-the-grand-staff"],
 "five-minute-piano-warm-up": ["why-your-hands-get-tense-at-the-piano", "piano-bench-height-posture", "run-your-own-piano-lesson"],
 "finger-independence-exercises": ["does-piano-playing-hurt-hands", "why-your-hands-get-tense-at-the-piano", "should-adults-learn-scales"],
 "reading-ledger-lines": ["how-to-read-the-grand-staff", "how-to-find-any-note-on-the-piano", "how-to-start-sight-reading"],
 "why-you-cannot-play-fast": ["how-to-practice-slowly", "why-your-hands-get-tense-at-the-piano", "how-to-practice-a-piece-you-cannot-play-yet"],
 "tempo-markings-explained": ["what-the-metronome-is-actually-for", "what-the-time-signature-tells-you", "what-playing-musically-actually-means"],
 "arpeggios-for-beginners": ["why-chord-changes-feel-impossible", "should-adults-learn-scales", "why-piano-fingering-numbers-matter"],
 "when-to-move-on-from-a-piece": ["choosing-your-first-piano-piece", "piano-plateau-month-four", "how-to-tell-if-you-are-actually-improving"],
 "repeat-signs-and-road-map": ["why-you-stop-every-time-you-make-a-mistake", "how-to-read-the-grand-staff", "what-the-time-signature-tells-you"],
 # --- added 2026-10-18: adult motives batch, 30 Jan - 8 Feb 2027 (see audit doc) ---
 "piano-and-the-aging-brain": ["is-it-too-late-to-learn-piano-at-40-50-60", "learning-piano-after-70", "how-to-memorize-a-piece-of-music"],
 "piano-for-stress-relief": ["why-your-hands-get-tense-at-the-piano", "practicing-piano-when-you-have-no-time", "piano-as-a-hobby-for-burnout"],
 "piano-apps-vs-a-real-teacher": ["learning-piano-without-a-teacher", "right-notes-still-sounds-wrong", "online-piano-lessons-vs-in-person"],
 "learning-piano-with-arthritis": ["does-piano-playing-hurt-hands", "caring-for-your-hands-as-a-pianist", "piano-for-seniors-keyboard-light-music"],
 "piano-method-book-for-adult-beginners": ["russian-school-vs-american-piano-method", "how-to-read-piano-notes-grand-staff", "choosing-your-first-piano-piece"],
 "piano-as-a-hobby-for-burnout": ["piano-for-stress-relief", "practicing-piano-when-you-have-no-time", "learning-piano-in-your-30s"],
 "embarrassed-to-be-an-adult-piano-beginner": ["adults-learn-piano-differently", "playing-piano-for-other-people", "why-you-stop-every-time-you-make-a-mistake"],
 "empty-nest-hobby-piano": ["learning-piano-at-50", "returning-to-piano-as-an-adult", "what-the-first-year-of-piano-actually-looks-like"],
 "online-piano-lessons-vs-in-person": ["how-to-choose-a-piano-teacher", "who-taught-the-person-teaching-you", "piano-apps-vs-a-real-teacher"],
 "piano-duets-for-adult-beginners": ["playing-for-a-small-audience-at-home", "learning-piano-in-retirement", "chamber-music-playing-with-strings"],
 # --- added 2026-10-27: SEO batch (easy songs, first chords, 80/20), 30 Jan - 1 Feb 2027 ---
 "easy-piano-songs-for-adult-beginners": ["piano-duets-for-adult-beginners", "how-to-count-music-out-loud", "how-to-find-any-note-on-the-piano", "piano-method-book-for-adult-beginners"],
 "first-piano-chords-for-beginners": ["piano-hand-position-curved-fingers", "how-to-find-any-note-on-the-piano", "how-to-read-piano-notes-grand-staff"],
 "80-20-rule-for-piano-practice": ["how-to-practice-piano-a-method-not-more-minutes", "how-long-to-practice-piano-each-day", "practicing-piano-when-you-have-no-time"],
 # --- added 2026-11-10: buyer guides and holiday gift guides ---
 "black-friday-digital-piano-and-keyboard-guide-2026": ["best-digital-piano-for-adult-beginners", "digital-piano-vs-keyboard", "what-piano-or-keyboard-should-i-buy-to-start"],
 "best-gifts-for-piano-players-2026": ["gifts-for-adult-piano-beginners", "stocking-stuffers-for-piano-players", "gifts-for-piano-teachers", "gifts-for-seniors-learning-piano"],
 "gifts-for-adult-piano-beginners": ["best-gifts-for-piano-players-2026", "what-piano-or-keyboard-should-i-buy-to-start", "adults-learn-piano-differently", "gifts-for-seniors-learning-piano"],
 "gifts-for-piano-teachers": ["best-gifts-for-piano-players-2026", "gratitude-and-the-teachers-who-pass-music-on", "how-to-choose-a-piano-teacher"],
 "stocking-stuffers-for-piano-players": ["best-gifts-for-piano-players-2026", "christmas-gifts-for-musicians", "gifts-for-adult-piano-beginners"],
 "christmas-gifts-for-musicians": ["best-gifts-for-piano-players-2026", "stocking-stuffers-for-piano-players", "hanukkah-gifts-for-music-lovers"],
 "hanukkah-gifts-for-music-lovers": ["christmas-gifts-for-musicians", "best-gifts-for-piano-players-2026", "stocking-stuffers-for-piano-players"],
 "gifts-for-seniors-learning-piano": ["learning-piano-in-retirement", "piano-for-seniors-keyboard-light-music", "best-gifts-for-piano-players-2026"],
 "best-digital-piano-for-adult-beginners": ["when-should-you-start-using-the-piano-pedal", "digital-piano-vs-keyboard", "what-piano-or-keyboard-should-i-buy-to-start", "weighted-vs-semi-weighted-keys"],
 "digital-piano-vs-keyboard": ["best-digital-piano-for-adult-beginners", "weighted-vs-semi-weighted-keys", "what-piano-or-keyboard-should-i-buy-to-start"],
 "weighted-vs-semi-weighted-keys": ["digital-piano-vs-keyboard", "best-digital-piano-for-adult-beginners", "61-vs-76-vs-88-keys"],
 "best-keyboard-for-beginners": ["61-vs-76-vs-88-keys", "digital-piano-vs-keyboard", "what-piano-or-keyboard-should-i-buy-to-start"],
 "61-vs-76-vs-88-keys": ["best-keyboard-for-beginners", "weighted-vs-semi-weighted-keys", "best-digital-piano-for-adult-beginners"],
 "yamaha-p145-vs-p225": ["best-digital-piano-for-adult-beginners", "roland-fp30x-vs-yamaha-p225", "weighted-vs-semi-weighted-keys"],
 "roland-fp30x-vs-yamaha-p225": ["yamaha-p145-vs-p225", "best-digital-piano-for-adult-beginners", "weighted-vs-semi-weighted-keys"],
 "best-headphones-for-digital-piano": ["best-digital-piano-for-adult-beginners", "how-to-practice-slowly", "best-sustain-pedal-for-digital-piano"],
 "what-is-a-hybrid-piano": ["best-premium-digital-pianos-for-returning-players", "are-digital-grand-pianos-worth-it", "weighted-vs-semi-weighted-keys"],
 "best-premium-digital-pianos-for-returning-players": ["what-is-a-hybrid-piano", "are-digital-grand-pianos-worth-it", "best-digital-piano-for-adult-beginners"],
 "are-digital-grand-pianos-worth-it": ["what-is-a-hybrid-piano", "best-premium-digital-pianos-for-returning-players", "digital-piano-vs-keyboard"],
 "best-digital-pianos-for-adult-beginners-in-the-uk": ["best-digital-piano-for-adult-beginners", "weighted-vs-semi-weighted-keys", "best-digital-pianos-for-adult-beginners-in-canada"],
 "best-digital-pianos-for-adult-beginners-in-canada": ["best-digital-piano-for-adult-beginners", "weighted-vs-semi-weighted-keys", "best-digital-pianos-for-adult-beginners-in-the-uk"],
 "best-sustain-pedal-for-digital-piano": ["when-should-you-start-using-the-piano-pedal", "best-digital-piano-for-adult-beginners", "best-headphones-for-digital-piano"],
 "how-to-choose-a-piano-bench-and-sit-at-the-right-height": ["piano-bench-height-posture", "does-piano-playing-hurt-hands", "best-digital-piano-for-adult-beginners"],
 "best-microphone-for-recording-piano-at-home": ["practicing-with-a-recording", "best-headphones-for-digital-piano", "how-to-practice-slowly"],
 # --- added 2026-11-14: thirty buyer-intent articles (batch 13) ---
 "best-digital-pianos-2026": ["best-digital-piano-for-adult-beginners", "best-digital-piano-under-1000", "best-portable-digital-piano"],
 "best-gifts-for-a-home-recording-hobbyist": ["best-gifts-for-piano-players-2026", "best-handheld-recorder-for-piano-practice", "best-audio-interface-for-beginners"],
 "best-digital-piano-under-1000": ["best-digital-pianos-2026", "best-digital-piano-under-500", "best-premium-digital-pianos-for-returning-players"],
 "best-birthday-gifts-for-a-pianist": ["best-gifts-for-piano-players-2026", "gifts-for-adult-piano-beginners", "christmas-gifts-for-musicians"],
 "best-digital-piano-under-500": ["best-digital-piano-under-300", "best-digital-piano-under-1000", "weighted-vs-semi-weighted-keys"],
 "best-portable-digital-piano": ["best-digital-pianos-2026", "roland-fp-10-vs-yamaha-p-145bt", "best-digital-piano-for-adult-beginners"],
 "best-digital-piano-for-classical-music": ["best-digital-pianos-2026", "best-sustain-pedal-for-digital-piano", "best-premium-digital-pianos-for-returning-players"],
 "best-88-key-weighted-keyboard-for-beginners": ["weighted-vs-semi-weighted-keys", "how-many-keys-do-i-need-piano", "best-digital-piano-for-adult-beginners"],
 "roland-fp-10-vs-yamaha-p-145bt": ["roland-fp-10-review", "yamaha-p145-vs-p225", "best-digital-piano-under-500"],
 "roland-fp-10-review": ["roland-fp-10-vs-yamaha-p-145bt", "best-digital-piano-under-500", "best-digital-piano-for-adult-beginners"],
 "best-digital-piano-under-300": ["best-digital-piano-under-500", "digital-piano-vs-keyboard", "weighted-vs-semi-weighted-keys"],
 "yamaha-p-145bt-vs-casio-px-s1100": ["casio-privia-px-s1100-review", "roland-fp-10-vs-yamaha-p-145bt", "yamaha-p145-vs-p225"],
 "casio-privia-px-s1100-review": ["yamaha-p-145bt-vs-casio-px-s1100", "best-portable-digital-piano", "best-digital-pianos-2026"],
 "best-handheld-recorder-for-piano-practice": ["zoom-h1n-vs-h4-essential-vs-h5", "practicing-with-a-recording", "best-microphone-for-recording-piano-at-home"],
 "best-audio-interface-for-beginners": ["best-audio-interface-under-200", "focusrite-scarlett-solo-vs-2i2", "best-microphone-for-recording-piano-at-home"],
 "best-audio-interface-under-200": ["best-audio-interface-for-beginners", "focusrite-scarlett-solo-vs-2i2", "home-recording-corner-on-a-budget"],
 "best-recording-bundle-under-300": ["home-recording-corner-on-a-budget", "best-audio-interface-for-beginners", "best-handheld-recorder-for-piano-practice"],
 "home-recording-corner-on-a-budget": ["best-recording-bundle-under-300", "best-handheld-recorder-for-piano-practice", "best-microphone-for-recording-piano-at-home"],
 "best-page-turner-pedal-for-ipad": ["best-tablet-for-sheet-music", "how-to-start-sight-reading", "reading-music-or-playing-by-ear"],
 "best-tablet-for-sheet-music": ["best-page-turner-pedal-for-ipad", "how-to-start-sight-reading", "reading-music-or-playing-by-ear"],
 "best-studio-monitors-under-300": ["yamaha-hs5-vs-presonus-eris-e5", "krk-rokit-5-vs-yamaha-hs5", "best-headphones-for-digital-piano"],
 "focusrite-scarlett-solo-vs-2i2": ["focusrite-scarlett-2i2-4th-gen-review", "best-audio-interface-for-beginners", "best-stereo-microphones-for-piano"],
 "best-stereo-microphones-for-piano": ["best-microphone-for-recording-piano-at-home", "focusrite-scarlett-solo-vs-2i2", "home-recording-corner-on-a-budget"],
 "best-88-key-weighted-midi-controller": ["how-to-connect-a-digital-piano-to-a-computer", "best-digital-piano-for-adult-beginners", "weighted-vs-semi-weighted-keys"],
 "focusrite-scarlett-2i2-4th-gen-review": ["focusrite-scarlett-solo-vs-2i2", "best-stereo-microphones-for-piano", "best-audio-interface-for-beginners"],
 "how-to-connect-a-digital-piano-to-a-computer": ["best-audio-interface-for-beginners", "best-88-key-weighted-midi-controller", "best-digital-piano-for-adult-beginners"],
 "krk-rokit-5-vs-yamaha-hs5": ["yamaha-hs5-vs-presonus-eris-e5", "best-studio-monitors-under-300", "best-headphones-for-digital-piano"],
 "yamaha-hs5-vs-presonus-eris-e5": ["krk-rokit-5-vs-yamaha-hs5", "best-studio-monitors-under-300", "best-headphones-for-digital-piano"],
 "zoom-h1n-vs-h4-essential-vs-h5": ["best-handheld-recorder-for-piano-practice", "practicing-with-a-recording", "best-stereo-microphones-for-piano"],
 "best-bookshelf-speakers-for-classical-music": ["best-studio-monitors-under-300", "a-holiday-listening-list-ten-piano-pieces", "how-to-listen-to-a-piano-recital"],
 # --- added 2026-11-16: buyer batch 14, 30 Jan - 8 Feb 2027 ---
 "do-i-need-an-audio-interface-for-a-digital-piano": ["best-audio-interface-for-beginners", "how-to-connect-a-digital-piano-to-a-computer", "practicing-with-a-recording"],
 "how-to-record-an-acoustic-piano-with-two-microphones": ["best-stereo-microphones-for-piano", "home-recording-corner-on-a-budget", "best-microphone-for-recording-piano-at-home"],
 "how-to-record-a-digital-piano-without-a-microphone": ["do-i-need-an-audio-interface-for-a-digital-piano", "practicing-with-a-recording", "how-to-connect-a-digital-piano-to-a-computer"],
 "how-to-use-a-midi-keyboard-with-a-laptop-or-ipad": ["best-88-key-weighted-midi-controller", "weighted-vs-semi-weighted-keys", "how-to-connect-a-digital-piano-to-a-computer"],
 "best-closed-back-headphones-for-piano-practice": ["best-headphones-for-digital-piano", "practicing-piano-in-an-apartment", "best-digital-piano-for-adult-beginners"],
 "best-music-gifts-under-100-for-pianists": ["best-birthday-gifts-for-a-pianist", "best-closed-back-headphones-for-piano-practice", "gifts-for-adult-piano-beginners"],
 "airturn-bt500s-2-vs-pageflip-dragonfly": ["best-page-turner-pedal-for-ipad", "best-tablet-for-sheet-music", "how-to-start-sight-reading"],
 "audient-evo-4-vs-focusrite-scarlett-solo": ["best-audio-interface-for-beginners", "focusrite-scarlett-solo-vs-2i2", "do-i-need-an-audio-interface-for-a-digital-piano"],
 "casio-cdp-s360-review": ["best-digital-piano-for-adult-beginners", "weighted-vs-semi-weighted-keys", "best-portable-digital-piano"],
 "best-digital-piano-for-adult-beginners-in-australia": ["best-digital-pianos-for-adult-beginners-in-the-uk", "best-digital-pianos-for-adult-beginners-in-canada", "weighted-vs-semi-weighted-keys"],
}

ANCHOR = '<aside class="card" style="display:flex;gap:16px;align-items:center;margin:34px 0 0;padding:18px 20px">'
MARK = "<!-- read-next -->"


def titles():
    """slug -> (title, live?) taken from the real files and the real queue."""
    out = {}
    for p in HERE.glob("*.html"):
        if p.name == "index.html":
            continue
        m = re.search(r"<h1[^>]*>(.*?)</h1>", p.read_text(encoding="utf-8", errors="replace"), re.S)
        if m:
            out[p.stem] = (re.sub(r"<[^>]+>", "", m.group(1)).strip(), True)
    man = QUEUE / "manifest.json"
    if man.exists():
        for a in json.loads(man.read_text(encoding="utf-8")):
            out.setdefault(a["slug"], (a["title"], False))
    return out


def block(slug, T, from_queue):
    """The read-next markup.

    ONLY LIVE ARTICLES may be linked. A live page that links a queued one is a 404 on
    her site - which is exactly what the first version of this script produced, and the
    morning check caught it. _publish.py re-runs this after every publish, so a queued
    article joins the web the day it goes live and nothing is lost by waiting.

    If fewer than three of an article's own picks are live, it is topped up from the
    articles that name IT as related - a real relation, not a filler link."""
    live_only = {s for s, (_, is_live) in T.items() if is_live}
    cand = list(RELATED.get(slug, []))
    cand += [s for s, rel in RELATED.items() if slug in rel and s not in cand]
    seen, picks = set(), []
    for s in cand:
        if s != slug and s in live_only and s not in seen:
            seen.add(s); picks.append(s)
    picks = picks[:3]
    if not picks:
        return ""
    pre = "" if from_queue else ""
    li = "\n".join(
        f'    <li style="margin:0 0 8px"><a href="{pre}{s}.html">{T[s][0]}</a></li>' for s in picks)
    return (f'{MARK}\n<div class="card" style="margin:34px 0 0;padding:18px 20px">\n'
            f'  <p style="margin:0 0 10px;font-weight:600">Read next</p>\n'
            f'  <ul style="margin:0;padding-left:20px">\n{li}\n  </ul>\n</div>\n')


def apply_to(path, slug, T, from_queue):
    """Insert before the author card when there is one; otherwise before </article>.
    Not every article carries the author aside, and two live ones did not - which is
    exactly the kind of thing that makes a 'it worked' report untrue."""
    t = path.read_text(encoding="utf-8")
    t = re.sub(re.escape(MARK) + r".*?</div>\n\n?", "", t, flags=re.S)   # idempotent (also the blank line it adds)
    t = t.replace("<!-- read-next: nothing live to link yet; _publish.py rebuilds this -->\n", "")
    b = block(slug, T, from_queue)
    if not b:
        # No live article to point at yet. Write the CLEANED text anyway, or a stale
        # block from an earlier run survives and keeps pointing at an unpublished page.
        # Leave a marker so the morning check knows this is waiting, not forgotten.
        note = "<!-- read-next: nothing live to link yet; _publish.py rebuilds this -->\n"
        if note not in t:
            for anchor in (ANCHOR, "    </article>", "</article>"):
                if anchor in t:
                    t = t.replace(anchor, note + anchor, 1)
                    break
        path.write_text(t, encoding="utf-8")
        return False
    for anchor in (ANCHOR, "    </article>", "</article>"):
        if anchor in t:
            path.write_text(t.replace(anchor, b + "\n" + anchor, 1), encoding="utf-8")
            return True
    return False


def main():
    T = titles()
    n = 0
    for p in sorted(HERE.glob("*.html")):
        if p.name != "index.html" and apply_to(p, p.stem, T, False):
            n += 1
    q = 0
    for p in sorted(QUEUE.glob("*.html")):
        if apply_to(p, p.stem, T, True):
            q += 1
    missing = sorted(s for s in T if s not in RELATED)
    print(f"read-next added to {n} live article(s) and {q} queued article(s)")
    if missing:
        print("NO MAP ENTRY (fix before they publish):", ", ".join(missing))
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
