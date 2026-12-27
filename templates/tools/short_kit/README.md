# short_kit — vidéos courtes en illustration plein écran

Outil créé le 27 déc. 2026 pour les scripts de janvier 2027 (`exports/2026-12-27_30DayScripts/`).

1. Un dossier `drafts/<date>_<Nom>/` avec `scene.js` (image : `DUR` et `frame(t)`) et `audio.py` (musique et bruitages : `music(sy, dur, vo)`).
2. Avec voix off : `vo_lines.json` (textes) et `vo_gaps.json` (silences avant chaque phrase). Les sous-titres suivent la voix automatiquement.
3. Rendu : `python3 templates/tools/short_kit/build.py <draft> <Nom> <exports/...> <dossier_temporaire> [dossier_voix]`
   - `--audio` refait seulement le son ; `--cues` affiche le minutage de la voix.
4. Contrôle : `qc.json` (format, volume, basses, texte hors zone sûre) et `qc_contact_sheet.png` dans le dossier `drafts/`.

- `kit.js` : couleurs et polices de la marque, titres, sous-titres, carte de fin (icône officielle, « Search EAZY88 »), personnages récurrents (Kevin l'araignée, le backpacker, le patron).
- Les basses sont limitées automatiquement (moins de 10 % sous 150 Hz) pour rester audibles sur un téléphone.
