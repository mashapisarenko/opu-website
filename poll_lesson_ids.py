import re,json,os
h=os.path.expanduser("~/mnt/Online piano university/")
t=open(h+"_reels/_shared/youtube_playalong/PUBLISH_LESSONS_2026-12-17.md",encoding="utf-8").read()
sec=t[t.index("## agent 7"):]
f=h+"opu-website/lesson_ids.json"
j=json.load(open(f)); new={}
for m in re.finditer(r"\b(SN|OCLC|IHB|OHN|JW|OCAF|EM)\b[^\n]{0,30}?lesson ([A-Za-z0-9_-]{11}) PUBLIC",sec):
    if m.group(1) not in j: new[m.group(1)]=m.group(2)
if new: j.update(new); json.dump(j,open(f,"w"),indent=1)
print(new, sorted(j))
