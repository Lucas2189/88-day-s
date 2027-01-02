# short_kit — vidéos courtes en illustration plein écran

Outil créé le 27 déc. 2026 pour les scripts de janvier 2027 (`exports/2026-12-27_30DayScripts/`).

1. Un dossier `drafts/<date>_<Nom>/` avec `scene.js` (image : `DUR` et `frame(t)`) et `audio.py` (musique et bruitages : `music(sy, dur, vo)`).
2. Avec voix off : `vo_lines.json` (textes) et `vo_gaps.json` (silences avant chaque phrase). Les sous-titres suivent la voix automatiquement.
3. Rendu : `python3 templates/tools/short_kit/build.py <draft> <Nom> <exports/...> <dossier_temporaire> [dossier_voix]`
   - `--audio` refait seulement le son ; `--cues` affiche le minutage de la voix.
4. Mise en page : `node templates/tools/short_kit/layout_check.cjs <dossier de travail> [pas=0.25]` après un aperçu ou un rendu. Signale les textes cachés par un dessin, les textes qui se chevauchent et les textes trop petits (moins de 27,5 px). Un signalement peut être voulu (texte barré, chiffre repeint) : regarder l'image avant de corriger.
5. Contrôle : `qc.json` (format, volume, basses, texte hors zone sûre) et `qc_contact_sheet.png` dans le dossier `drafts/`.

- `kit.js` : couleurs et polices de la marque, titres, sous-titres, carte de fin (icône officielle, « Search EAZY88 »), personnages récurrents (Kevin l'araignée, le backpacker, le patron).
- Les basses sont limitées automatiquement (moins de 10 % sous 150 Hz) pour rester audibles sur un téléphone.

## Décors et personnages ajoutés (semaine du 11 janvier)

- `van(x, y, s, {dist, win, roof, …})` : le van orange, roues au sol en (x, y) ; `win` = dessins des trois fenêtres, `roof` = objet posé sur le toit.
- `outback(t, x, gy, {…})` : ciel, collines, route et terre rouge qui défilent avec la distance `x`.
- `pal(x, y, s, {style, hair, mood, …})` : les colocataires du dortoir (`bob`, `curly`, `bun`, `beard`, `short`).
- Ne pas lancer deux rendus dans le même dossier de travail : le premier terminé efface les images de l'autre.

## Pack de la semaine

`python3 templates/tools/weekly_pack.py <début> <fin> <fichier.md>` crée le document à programmer (liens et textes TikTok, YouTube, Facebook) à partir de `reels_plan.json`.
