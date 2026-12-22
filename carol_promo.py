"""Puts the book + 40-minute carol video box on every christmas/ page (idempotent).
Run after make_christmas_lesson_pages.py."""
import glob, re
A, B = '<!--opu-carol-promo-->', '<!--/opu-carol-promo-->'
V = 'https://www.youtube.com/watch?v=PyVkZn9fVNY'
T = '?tag=musicalgalaxi-20'
BTN = 'display:inline-block;margin:0 8px 8px 0;padding:10px 16px;border-radius:999px;font-weight:700;text-decoration:none;'
BOX = A + f'''<div style="display:flex;flex-wrap:wrap;gap:16px;align-items:center;margin:20px 0;padding:16px 18px;border:1px solid #e8b84b;border-radius:14px;background:#fffaf0">
<img src="../images/easy-christmas-piano-for-adults-cover-600.webp" width="84" height="109" alt="Easy Christmas Piano for Adults, book cover" loading="lazy" style="flex:0 0 auto;border-radius:4px">
<div style="flex:1 1 260px"><p style="margin:0 0 10px"><strong>All 15 carols, two ways.</strong> The scores and stories are in my book, Easy Christmas Piano for Adults. All 15 lessons are in one 40-minute video.</p>
<a href="{V}" target="_blank" rel="noopener" style="{BTN}background:#14213d;color:#fff">Watch all 15 lessons</a>
<a href="https://www.amazon.com/dp/B0HV28CBVT{T}" target="_blank" rel="noopener sponsored" style="{BTN}background:#8b1a2b;color:#fff">Kindle, delivered instantly</a>
<a href="https://www.amazon.com/dp/B0HTW91GNG{T}" target="_blank" rel="noopener sponsored" style="{BTN}background:#fff;color:#8b1a2b;border:1px solid #8b1a2b">Paperback on Amazon</a>
<p class="muted" style="margin:0;font-size:.8rem">As an Amazon Associate I earn from qualifying purchases.</p></div></div>
''' + B + '\n'
for f in sorted(glob.glob('christmas/*.html')):
    s = open(f, encoding='utf-8').read()
    s = re.sub(re.escape(A) + '.*?' + re.escape(B) + '\n?', '', s, flags=re.S)
    if f.endswith('index.html'):
        i = s.index('</h1>'); i = s.index('</p>', i) + 4; s = s[:i] + '\n' + BOX + s[i:]
    else:
        i = s.index('<h2>The story of') if '<h2>The story of' in s else s.index('<h2>How to start')
        s = s[:i] + BOX + s[i:]
    open(f, 'w', encoding='utf-8').write(s); print('ok', f)
