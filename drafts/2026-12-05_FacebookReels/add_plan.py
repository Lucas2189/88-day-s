"""Add one entry to reels_plan.json from an export folder's caption file.
Usage (from the repo root): python3 drafts/2026-12-05_FacebookReels/add_plan.py <date> <Name>"""
import json
import sys

date, name = sys.argv[1], sys.argv[2]
P = 'drafts/2026-12-05_FacebookReels/reels_plan.json'
d = f'exports/{date}_{name}'
cap = open(f'{d}/Eazy88_TikTok_{name}_Caption.txt').read()
ig = cap.split('=== TIKTOK / INSTAGRAM CAPTION ===\n')[1].split('\n\n=== YOUTUBE SHORTS TITLE ===')[0].strip()
yt = cap.split('=== YOUTUBE SHORTS TITLE ===\n')[1].strip()
line = 'free on the App Store.'
assert ig.count(line) == 1 and len(ig) <= 2200 and len(yt) <= 100, (ig.count(line), len(ig), len(yt))
desc = ig.replace(line, line[:-1] + ': https://apps.apple.com/au/app/eazy88/id6759782986')
vid = f'{d}/Eazy88_TikTok_{name}_A.mp4'
e = {"date_adelaide": date, "time_adelaide": "18:35", "video": vid,
     "video_url": "https://raw.githubusercontent.com/Lucas2189/88-day-s/claude/eazy88-marketing-setup-iy0rc9/" + vid,
     "description": desc, "instagram_caption": ig, "status_facebook": "planned", "status_instagram": "planned",
     "youtube_title": yt, "youtube_description": desc, "status_youtube": "planned", "status_tiktok": "Lucas posts it by hand"}
p = json.load(open(P))
p = [x for x in p if x.get('video') != vid] + [e]
p.sort(key=lambda x: x['date_adelaide'])
open(P, 'w').write(json.dumps(p, indent=1, ensure_ascii=False) + '\n')
print(date, name, len(yt), 'chars YT title;', len(ig), 'chars caption')
