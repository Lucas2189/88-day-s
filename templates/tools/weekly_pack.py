"""Weekly posting pack for Lucas (Markdown), built from reels_plan.json: video link + texts to copy for TikTok, YouTube and Facebook.
  python3 templates/tools/weekly_pack.py 2027-01-11 2027-01-17 exports/2027-01-11_PackSemaine/Eazy88_Pack_11-17_janvier.md
"""
import json
import os
import sys
from datetime import date

a, b, out = sys.argv[1:4]
J = ['Lundi', 'Mardi', 'Mercredi', 'Jeudi', 'Vendredi', 'Samedi', 'Dimanche']
M = ['', 'janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre']
DAY_OF = {'FirstDraw': "**Ne pas programmer à l'avance :** je revérifie la règle visa le jour même et je te dis quand la poster.",
          'SevenWeeks': "**Ne pas programmer à l'avance :** je revérifie la règle visa le jour même et je te dis quand la poster."}
MORE = {'OutbackSlot': 'Vidéo en boucle : la légende entière est utile (elle précise que c\'est un jeu).',
        'FourTexts': 'Vidéo en boucle : coller la légende entière.', 'FreeThings': 'Vidéo en boucle : coller la légende entière.', 'FirstFarmShift': 'Vidéo en boucle : coller la légende entière.'}
fr = lambda d: f'{d.day} {M[d.month]}'  # noqa: E731
P = [e for e in json.load(open('drafts/2026-12-05_FacebookReels/reels_plan.json')) if a <= e['date_adelaide'] <= b]
d0, d1 = date.fromisoformat(a), date.fromisoformat(b)
box = lambda s: f'```text\n{s}\n```'  # noqa: E731
L = [f'# Du {fr(d0)} au {fr(d1)} {d1.year} : {len(P)} vidéos à poster ou à programmer', '',
     "Instagram est publié par Claude. Il te reste TikTok, YouTube et Facebook. Heures d'Adélaïde.", '',
     '**À programmer en une fois, sur ordinateur, avec les outils gratuits des plateformes :**',
     "- TikTok Studio (jusqu'à 10 jours d'avance). À activer sur **chaque** vidéo : **AI-generated content** et **Disclose content > Your brand**. Ne pas cocher « Branded content ».",
     '- YouTube Studio : « Programmer », visibilité publique, « Non conçu pour les enfants ». Le Short du lundi soir est envoyé par Claude.',
     '- Meta Business Suite : Reel sur la Page Eazy88.', '', 'Pour enregistrer une vidéo : ouvrir le lien, puis « Enregistrer la vidéo sous ».', '', '---', '']
for e in P:
    d = date.fromisoformat(e['date_adelaide']); n = e['video'].split('/')[1].split('_', 1)[1]; eve = e['time_adelaide'] > '15'
    L += [f"## {J[d.weekday()]} {fr(d)}, {e['time_adelaide'].replace(':', ' h ')} : {n}", '']
    L += [x for k in (DAY_OF, MORE) if n in k for x in (k[n], '')]
    L += [f"[Ouvrir la vidéo]({e['video_url']})", '', '**TikTok**', box(e['instagram_caption'])]
    if d.weekday() == 0 and eve: L += ['**YouTube** : envoyé par Claude ce soir-là, rien à faire.', '']
    else: L += ['**YouTube : titre**', box(e['youtube_title']), '**YouTube : description**', box(e['youtube_description'])]
    L += ['**Facebook**', box(e['description']), '', '---', '']
os.makedirs(os.path.dirname(out), exist_ok=True)
open(out, 'w').write('\n'.join(L).rstrip('-\n ') + '\n')
print(len(P), 'videos,', open(out).read().count('```') // 2, 'boxes')
