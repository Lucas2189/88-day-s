"""Tableau Excel de toutes les publications (à relancer pour le mettre à jour).

    python3 templates/tools/publications_table.py exports/2026-12-27_TableauPublications/Eazy88_Publications.xlsx [AAAA-MM-JJ]

Sources : drafts/2026-12-05_FacebookReels/reels_plan.json (depuis le 5 déc.) et, avant cette date, le relevé réel du
12 déc. 2026 (Windsor : TikTok, Instagram, YouTube), le bilan Facebook du 5 déc. et analytics/content-tracker.csv.
Rien n'est deviné : ce qui n'est pas confirmé est marqué « À vérifier ».
"""
import csv, datetime as dt, glob, json, os, re, subprocess, sys
from openpyxl import Workbook
from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter as L
from openpyxl.worksheet.datavalidation import DataValidation

OUT = sys.argv[1]
TODAY = dt.date.fromisoformat(sys.argv[2]) if len(sys.argv) > 2 else (dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=10.5)).date()
RAW = 'https://raw.githubusercontent.com/Lucas2189/88-day-s/claude/eazy88-marketing-setup-iy0rc9/'
P, G, A, V, N, X = 'Publié', 'Programmé', 'À poster', 'À vérifier', 'Non publié', '–'
YT = 'https://www.youtube.com/watch?v='
D = dt.date
# date, dossier, titre, en bref, thème, TikTok, Instagram, YouTube, Facebook, remarque, id YouTube
OLD = 'Vidéo faite avant cet espace de travail'
NF = 'TikTok : introuvable au relevé du 12 déc.'
HIST = [
 (None, '', 'Keep track of your workdays', "Présentation de l'app", 'Eazy88', X, X, P, X, OLD + ' ; date inconnue, avant le 19 nov.', ''),
 (None, '', 'Sound familiar? (payslips in your email)', 'Les fiches de paie perdues dans les mails', 'Eazy88', X, X, P, X, OLD + ' ; date inconnue, avant le 19 nov.', ''),
 (D(2026, 10, 31), '', 'Melbourne Cup Day public holiday', 'Le jour férié de la Melbourne Cup', 'Actu', P, X, X, X, OLD, ''),
 (D(2026, 11, 1), '', 'How many days have you logged?', 'Combien de jours as-tu notés ?', 'Eazy88', P, X, X, X, OLD, ''),
 (D(2026, 11, 3), '', "When someone asks how many days you've done", "Quand on te demande combien de jours tu as faits", 'Eazy88', P, X, X, X, OLD, ''),
 (D(2026, 11, 5), '', "Before I forget this week's shifts", "Noter ses journées avant d'oublier", 'Eazy88', P, X, X, X, OLD, ''),
 (D(2026, 11, 7), '2026-11-07_VisaBallot', "Visa ballot: what's confirmed", 'Le tirage au sort des visas : ce qui est confirmé', 'Visa', P, P, P, X, 'Boost payant sur Instagram', ''),
 (D(2026, 11, 9), '2026-11-07_CarChecks', 'Buying a car or van? 3 checks before you pay', "3 vérifications avant d'acheter un van", 'Van', P, P, P, X, '', ''),
 (D(2026, 11, 10), '2026-11-08_SixMonthRule', '6 Months With One Employer? Your Job May Be Exempt', 'La règle des 6 mois chez un employeur', 'Visa', P, P, P, X, '', ''),
 (D(2026, 11, 12), '2026-11-08_VisaGrantLocation', "Waiting on Your Working Holiday Visa? Don't Book Flights Yet", 'Ne pas réserver son vol trop tôt', 'Visa', P, P, P, X, '', 'LQOl9uLigLE'),
 (D(2026, 11, 16), '2026-11-14_BallotUpdate', "Visa Ballot Being Reconsidered: What's Confirmed", 'Le tirage au sort remis en question', 'Visa', P, P, P, X, '', ''),
 (D(2026, 11, 17), '2026-11-16_ParkingSignPOV', 'POV: You Found Parking in Australia. Now Read the Sign', 'Le panneau de parking illisible', 'Humour', P, P, P, X, 'Instagram et YouTube : le 18 nov.', ''),
 (D(2026, 11, 19), '2026-11-19_HostelFridgePOV', 'POV: The Hostel Fridge After One Week', "Le frigo de l'auberge", 'Humour', P, V, V, X, 'Seul TikTok est confirmé', ''),
 (D(2026, 11, 21), '2026-11-19_JustDownTheRoadPOV', 'POV: An Aussie Says It\'s "Just Down the Road"', '« Juste au bout de la route » : 6 heures', 'Humour', P, V, V, X, 'Seul TikTok est confirmé', ''),
 (D(2026, 11, 25), '2026-11-25_RulesChange120', "It's Official: 88 Days Becomes 120 Days", 'Les 88 jours passent à 120', 'Visa', P, P, V, X, '', ''),
 (D(2026, 11, 26), '2026-11-23_RoofStackPOV', 'POV: 4 Backpackers Pack One Van for a Road Trip', '4 backpackers, 1 van, 0 tente', 'Humour', P, P, V, X, '', ''),
 (D(2026, 11, 27), '2026-11-23_FreeCampPOV', 'POV: Finding a Free Spot to Sleep in Your Van at 9 PM', 'Trouver où dormir à 21 h', 'Humour', P, P, V, X, '', ''),
 (D(2026, 11, 28), '2026-11-23_NeverHadAProblemPOV', 'POV: You Bought a Van From a Backpacker', '« Jamais eu un problème » avec ce van', 'Humour', P, P, V, X, '', ''),
 (D(2026, 11, 29), '2026-11-25_RoosAtDuskPOV', 'POV: Driving Through the Outback at Dusk', 'Les kangourous au crépuscule', 'Humour', P, P, P, P, '', '0jGbUsXoZIA'),
 (D(2026, 11, 30), '2026-11-28_DormEarlyFlightPOV', 'POV: Someone in Your Dorm Has an Early Flight', 'Le voisin de dortoir qui part à 5 h', 'Humour', P, P, V, P, '', ''),
 (D(2026, 12, 1), '2026-11-28_FarmHeatPOV', 'POV: Day 1 of Farm Work in the Aussie Summer', 'La chaleur à la ferme', 'Humour', P, P, P, P, '', 'Xee_HCjYqmQ'),
 (D(2026, 12, 2), '2026-11-29_HowToRegister', 'How to Register for a Second or Third Working Holiday Visa', "S'inscrire pour un 2e ou 3e visa", 'Visa', V, N, V, P, NF, ''),
 (D(2026, 12, 3), '2026-11-25_FliesPOV', 'POV: You Opened the Van Door in the Outback', 'Les mouches dans le van', 'Humour', V, N, V, P, NF, ''),
 (D(2026, 12, 4), '2026-11-28_AussieSlangPOV', 'POV: Your Aussie Boss Explains the Job on Day 1', "L'argot du patron, partie 1", 'Humour', P, P, P, P, '', 'zZZuEOJcMpM'),
]
STOCK = [
 ('2026-11-14_FirstShiftSetup', 'Just Landed in Australia? 3 Things to Sort Before Your First Shift', "3 choses à régler avant le premier shift", 'Conseil', 'Aucune trace de publication ; faits de novembre à revérifier avant de poster'),
 ('2026-11-17_PieceRates', 'Paid Per Bucket? You Still Get a Daily Minimum', 'Payé au seau : le minimum garanti', 'Argent', 'Jamais publiée ; remplacée par BucketPay (12 janv., midi)'),
 ('2026-11-19_Day1POV', 'POV: Day 1 of Your 88 Days Is Done… Only 87 to Go', 'Plus que 87 jours', 'Humour', 'Aucune trace de publication'),
]
INFO = {  # en bref, thème
 'BeachSinkPOV': ('Le van ensablé à la plage', 'Humour'), 'ShortcutPOV': ('Le raccourci du GPS : 120 km de piste', 'Humour'), 'ProofOfWork': ('Garder la preuve de ses 88 jours', 'Visa'),
 'OneMoreRowPOV': ('« Encore une rangée »', 'Humour'), 'LastServoPOV': ('La dernière station avant 400 km', 'Humour'), 'PayslipHuntPOV': ('Chercher toutes ses fiches de paie', 'Humour'),
 'RoomScamsReel': ('Arnaques à la location de chambre', 'Conseil'), 'BringAPlatePOV': ("L'argot du patron : « bring a plate »", 'Humour'), 'ThreeSongsPOV': ('Pas de réseau, 3 chansons', 'Humour'),
 'RainedOffPOV': ('Réveil à 4 h 30… et il pleut', 'Humour'), 'RoadTrainPOV': ('Un road train double le van', 'Humour'), 'FlatOutPOV': ("L'argot du patron : « flat out »", 'Humour'),
 'HuntsmanPOV': ("L'araignée dans le van", 'Humour'), 'AdventMeltPOV': ("Le calendrier de l'Avent qui fond", 'Humour'), 'ChrissieLunchPOV': ('Le repas de Noël du patron', 'Humour'),
 'RoomScamPOV': ('La chambre trop parfaite (conseil court)', 'Conseil'), 'FairyLightsPOV': ('Les guirlandes ont vidé la batterie', 'Humour'), 'SecretSantaPOV': ('Le Père Noël secret à 10 $', 'Humour'),
 'CallHomePOV': ("L'appel à la famille le jour de Noël", 'Humour'), 'BoxingDayTestPOV': ('Le cricket expliqué par le patron', 'Humour'), 'WhatDayPOV': ('On est quel jour ?', 'Humour'),
 'ShadeChasePOV': ("Garé à la seule place à l'ombre", 'Humour'), 'NYEBunkPOV': ('Un lit pour le Nouvel An', 'Humour'), 'NYEPlanPOV': ('Le groupe qui organise le Nouvel An', 'Humour'),
 'MidnightPOV': ('Endormi avant minuit au Nouvel An', 'Humour'), 'ResolutionsPOV': ('Les résolutions 2027', 'Humour'), 'CactusPOV': ("L'argot du patron : la reprise", 'Humour'), 'SandPOV': ('Du sable partout dans le van', 'Humour'),
 'SlangTest': ("Test d'argot : 5 sur 5 ?", 'Quiz / argot'), 'Kevin1': ('Kevin, épisode 1 : la rencontre', 'Kevin'), 'Sydney500': ('Arriver à Sydney avec 500 $', 'Argent'), 'FirstFarmShift': ('5 choses avant le premier jour à la ferme', 'Conseil'),
 'YeahNah': ('« Yeah, nah » ou « nah, yeah » ?', 'Quiz / argot'), 'HostelDryer': ("Le sèche-linge de l'auberge", 'Humour'), 'SevenWeeks': ('Plus que 7 semaines pour les 88 jours', 'Visa'),
 'BossTest': ("Qu'a dit ton patron ?", 'Quiz / argot'), 'Fruit423': ('Un sac de fruits à 423 $', 'Conseil'), 'Kevin2': ('Kevin, épisode 2 : le pare-soleil', 'Kevin'), 'FarmWeekPay': ('32,18 $ de l\'heure : ce qui reste', 'Argent'),
 'Renamed': ('Les Australiens changent ton prénom', 'Quiz / argot'), 'DormPeople': ('Les 5 personnes de chaque dortoir', 'Humour'), 'FirstDraw': ('Demain, le premier tirage au sort', 'Visa'),
 'TrueFalse': ("Vrai ou faux : l'Australie", 'Quiz / argot'), 'VanDies': ("En panne dans l'outback : marcher ou rester ?", 'Conseil'), 'Kevin3': ('Kevin, épisode 3 : les jours sur le mur', 'Kevin'),
 'FreeThings': ('5 choses gratuites', 'Conseil'), 'MateLevels': ('Les 5 niveaux de « mate »', 'Quiz / argot'), 'BackpackerMaths': ('Les maths du backpacker', 'Humour'), 'FreeTrial': ("L'essai gratuit est-il légal ?", 'Argent'),
 'WordWar': ("Les mots qui changent d'un État à l'autre", 'Quiz / argot'), 'SwimABC': ('Où nager : A, B ou C ?', 'Conseil'), 'TwoDollars': ('La vérification à 2 $ avant le van', 'Van'), 'FourTexts': ('4 SMS à envoyer au patron', 'Conseil'),
 'HowYaGoing': ("« How ya going? » n'est pas une question", 'Quiz / argot'), 'Kevin4': ("Kevin, épisode 4 : les règles de l'auberge", 'Kevin'), 'LostMoney': ("L'argent oublié en partant", 'Argent'),
 'FarmQuiz': ("Quiz d'argot de la ferme", 'Quiz / argot'), 'TierList': ('5 façons de compter ses jours, classées', 'Eazy88'),
 'FarmJobSearch': ('Trouver un job de ferme sur Workforce Australia', 'Conseil'), 'BucketPay': ('Payé au seau : le minimum par jour', 'Argent'), 'JobAdFlags': ('SMS de ferme : drapeau rouge ou vert ?', 'Conseil'), 'OutbackSlot': ("Mets pause : ton prochain job dans l'outback", 'Humour'), 'CardFee': ('Fini les frais de carte bancaire', 'Argent'), 'FortyDegrees': ('40 °C à la ferme : faut-il continuer ?', 'Conseil'), 'Town312': ('POV : une ville de 312 habitants', 'Humour'),
}
TT_SEEN = {'ShortcutPOV', 'OneMoreRowPOV', 'RoomScamsReel'}                 # relevé TikTok du 12 déc.
TT_MISSING = {'BeachSinkPOV', 'ProofOfWork', 'LastServoPOV', 'PayslipHuntPOV'}
NOTE = {'FirstFarmShift': 'Boucle : coller la légende entière', 'FreeThings': 'Boucle : coller la légende entière', 'FourTexts': 'Boucle : coller la légende entière (les 4 SMS)',
        'SevenWeeks': 'À publier ce jour-là ; règle visa revérifiée avant', 'FirstDraw': 'À publier ce jour-là ; règle visa revérifiée avant',
        'TwoDollars': 'Prix de 2 $ revérifié avant', 'LostMoney': 'Taxe de 65 % revérifiée avant',
        'FarmJobSearch': 'Remplace la vidéo retirée le 2 janv. ; étapes revérifiées avant', 'OutbackSlot': 'Boucle : « pause » = le jeu', 'CardFee': 'Règle revérifiée avant'}

def media(folder):
    f = glob.glob(f'exports/{folder}/*_A.mp4') if folder else []
    if not f: return None, '', ''
    s = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f[0]], capture_output=True, text=True).stdout)
    return round(s), 'voix IA' if glob.glob(f'exports/{folder}/*Voiceover*') else 'musique', RAW + f[0]

rows = []
for d, fo, ti, br, th, tt, ig, yt, fb, no, yid in HIST:
    rows.append(['Publiée', d, ti, br, th, *media(fo), tt, ig, yt, fb, no, yid])
for e in json.load(open('drafts/2026-12-05_FacebookReels/reels_plan.json')):
    d = D.fromisoformat(e['date_adelaide']); fo = e['video'].split('/')[1]; k = fo.split('_', 1)[1]; br, th = INFO[k]
    ok = lambda s: str(e.get(s, '')).lower().startswith('published')  # noqa: E731
    due = d > TODAY or (d == TODAY and not ok('status_instagram')); no = (['12 h 35 (2e post du jour)'] if e['time_adelaide'] < '15' else []) + ([NOTE[k]] if k in NOTE else [])
    st = lambda s: P if ok(s) else (G if due else N)  # noqa: E731
    yt = P if ok('status_youtube') or str(e.get('status_youtube')).startswith('posted') else (A if 'by hand' in str(e.get('status_youtube')) else st('status_youtube'))
    tt = P if k in TT_SEEN or str(e.get('status_tiktok')).startswith('posted') else (A if due else V)
    if k in TT_MISSING: no.append(NF)
    m = re.search(r'watch\?v=([\w-]{11})', str(e.get('status_youtube')))
    rows.append(['À venir' if due else 'Publiée', d, e['youtube_title'].replace(' #Shorts', ''), br, th, *media(fo), tt, st('status_instagram'), yt,
                 P if ok('status_facebook') or str(e.get('status_facebook')).startswith('posted') else A, ' ; '.join(no), m.group(1) if m else ''])
for fo, ti, br, th, no in STOCK:
    rows.append(['En réserve', None, ti, br, th, *media(fo), N, N, N, N, no, ''])

# ---------- classeur
F = lambda **k: Font(name='Arial', size=k.pop('size', 10), **k)  # noqa: E731
fill = lambda c: PatternFill('solid', start_color=c, end_color=c)  # noqa: E731
INK, ORANGE, CREAM = '2B241C', 'D9622F', 'FDF3E3'; line = Border(bottom=Side(style='thin', color='E5DCCB'))
JOURS = ['lun.', 'mar.', 'mer.', 'jeu.', 'ven.', 'sam.', 'dim.']
wb = Workbook(); ws = wb.active; ws.title = 'Publications'
HEAD = ['État', 'Date', 'Jour', 'Titre de la vidéo', 'En bref', 'Thème', 'Durée (s)', 'Son', 'TikTok', 'Instagram', 'YouTube', 'Facebook', 'Vidéo', 'Remarque']
ws['A1'] = 'Eazy88 · Toutes les publications vidéo'; ws['A1'].font = F(size=16, bold=True, color=ORANGE)
ws['A2'] = f"Situation au {TODAY.strftime('%d/%m/%Y')}. Publications à venir : 18 h 35, heure d'Adélaïde, sauf mention « 12 h 35 » en remarque. Change un statut avec la liste dans la case : la couleur suit."
ws['A2'].font = F(color='6B6155'); H = 4
for i, h in enumerate(HEAD, 1):
    c = ws.cell(H, i, h); c.font = F(bold=True, color='FFFFFF'); c.fill = fill(INK); c.alignment = Alignment(horizontal='center' if i in (2, 3, 7, 8, 9, 10, 11, 12, 13) else 'left', vertical='center', wrap_text=True)
for n, (et, d, ti, br, th, du, so, url, tt, ig, yt, fb, no, yid) in enumerate(rows, H + 1):
    vals = [et, d, JOURS[d.weekday()] if d else '', ti, br, th, du, so, tt, ig, yt, fb, 'Ouvrir' if url else '', no]
    for i, v in enumerate(vals, 1):
        c = ws.cell(n, i, v); c.font = F(bold=i == 4); c.border = line
        c.alignment = Alignment(horizontal='center' if i in (2, 3, 7, 8, 9, 10, 11, 12, 13) else 'left', vertical='center', wrap_text=i in (4, 5, 14))
    ws.cell(n, 2).number_format = 'dd/mm/yyyy'
    if url: c = ws.cell(n, 13); c.hyperlink = url; c.font = F(underline='single', color='0B6B5D')
    if yid: c = ws.cell(n, 11); c.hyperlink = YT + yid; c.font = F(underline='single')
    ws.row_dimensions[n].height = 29
last = H + len(rows)
for i, w in enumerate([11, 12, 7, 54, 40, 13, 9, 10, 12, 12, 12, 12, 9, 44], 1): ws.column_dimensions[L(i)].width = w
ws.row_dimensions[1].height = 26; ws.row_dimensions[H].height = 24
ws.freeze_panes = f'E{H + 1}'; ws.auto_filter.ref = f'A{H}:N{last}'; ws.sheet_view.showGridLines = False
COL = {P: ('CDEFD9', '14612F'), G: ('D5ECE8', '0B5C50'), A: ('FFE3B8', '8A4B00'), V: ('FFF3B0', '6E5600'), N: ('EDE6DA', '6B6155')}
rng = f'I{H + 1}:L{last}'
for k, (bg, fg) in COL.items(): ws.conditional_formatting.add(rng, CellIsRule(operator='equal', formula=[f'"{k}"'], fill=fill(bg), font=Font(color=fg, bold=True)))
for k, bg in (('À venir', CREAM), ('En réserve', 'EDE6DA')): ws.conditional_formatting.add(f'A{H + 1}:A{last}', CellIsRule(operator='equal', formula=[f'"{k}"'], fill=fill(bg), font=Font(bold=True, color=INK)))
dv = DataValidation(type='list', formula1='"' + ','.join([P, G, A, V, N, X]) + '"', allow_blank=True); ws.add_data_validation(dv); dv.add(rng)
ws.page_setup.orientation = 'landscape'; ws.page_setup.paperSize = 9; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True; ws.print_title_rows = f'{H}:{H}'

rs = wb.create_sheet('Résumé'); rs.sheet_view.showGridLines = False
rs['A1'] = 'Résumé par plateforme'; rs['A1'].font = F(size=16, bold=True, color=ORANGE)
def head(r, vs):
    for i, v in enumerate(vs, 1): c = rs.cell(r, i, v); c.font = F(bold=True, color='FFFFFF'); c.fill = fill(INK); c.alignment = Alignment(horizontal='left' if i == 1 else 'center', vertical='center')
head(3, ['Statut', 'TikTok', 'Instagram', 'YouTube', 'Facebook'])
for r, k in enumerate([P, G, A, V, N], 4):
    c = rs.cell(r, 1, k); c.font = F(bold=True, color=COL[k][1]); c.fill = fill(COL[k][0]); c.border = line
    for j, col in enumerate('IJKL', 2): c = rs.cell(r, j, f'=COUNTIF(Publications!${col}${H + 1}:${col}${last},$A{r})'); c.font = F(); c.alignment = Alignment(horizontal='center'); c.border = line
head(11, ['Vidéos', 'Nombre'])
for r, k in enumerate(['Publiée', 'À venir', 'En réserve'], 12):
    rs.cell(r, 1, k).font = F(); c = rs.cell(r, 2, f'=COUNTIF(Publications!$A${H + 1}:$A${last},$A{r})'); c.font = F(); c.alignment = Alignment(horizontal='center')
rs.cell(15, 1, 'Total').font = F(bold=True); c = rs.cell(15, 2, '=SUM(B12:B14)'); c.font = F(bold=True); c.alignment = Alignment(horizontal='center')
head(18, ['Ce que veulent dire les statuts', '', '', '', ''])
LEG = [(P, 'La publication est confirmée. Sur YouTube, la case ouvre le Short quand son lien est connu.'), (G, "Claude la publiera automatiquement à l'heure prévue."),
       (A, 'À faire à la main par Lucas. TikTok : avec les labels « AI-generated content » et « Your brand ». Facebook : la Page est déconnectée de Windsor depuis le 22 décembre ; si elle est reconnectée, Claude publie. YouTube : depuis le 30 décembre, Windsor gratuit ne permet qu\'un envoi par semaine (gardé pour le lundi).'),
       (V, "Pas de confirmation. Lucas a pu poster la vidéo, mais on n'en a pas la preuve : les lectures Windsor sont en pause depuis le 21 décembre."),
       (N, "Aucune publication trouvée sur cette plateforme."), (X, "Pas de publication prévue ou connue sur cette plateforme (la Page Facebook n'existe que depuis le 29 novembre).")]
for r, (k, t) in enumerate(LEG, 19):
    c = rs.cell(r, 1, k); c.font = F(bold=True, color=COL.get(k, ('', INK))[1]); c.alignment = Alignment(vertical='center')
    if k in COL: c.fill = fill(COL[k][0])
    rs.merge_cells(start_row=r, start_column=2, end_row=r, end_column=9); c = rs.cell(r, 2, t); c.font = F(); c.alignment = Alignment(wrap_text=True, vertical='center'); rs.row_dimensions[r].height = 56
rs.cell(26, 1, "Sources : plan de publication (depuis le 5 déc.) ; relevé réel TikTok, Instagram et YouTube du 12 déc. 2026 ; bilan Facebook du 5 déc. ; suivi analytics/content-tracker.csv.").font = F(size=9, color='6B6155')
rs.column_dimensions['A'].width = 32
for c in 'BCDEFGHI': rs.column_dimensions[c].width = 13
rs.page_setup.orientation = 'landscape'; rs.page_setup.paperSize = 9; rs.page_setup.fitToWidth = 1; rs.page_setup.fitToHeight = 1; rs.sheet_properties.pageSetUpPr.fitToPage = True
wb.save(OUT); print(len(rows), 'vidéos', TODAY)
