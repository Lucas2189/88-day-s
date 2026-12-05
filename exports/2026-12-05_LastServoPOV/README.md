# Eazy88 TikTok — LastServoPOV (version A) · série « van »

Produit le 5 déc. 2026. **Statut : export final, non publié.** Coût : 0 crédit (rendu local).
Brief : `briefs/2026-12-05_last-servo-pov.md`.

| Fichier | Contenu |
|---|---|
| `Eazy88_TikTok_LastServoPOV_A.mp4` | 1080×1920, 30 fps, 8,4 s, H.264 + AAC stéréo, sons et musique originaux, **sans voix off** |
| `Eazy88_TikTok_LastServoPOV_Cover.png` | Cover (= première image) |
| `Eazy88_TikTok_LastServoPOV_Caption.txt` | Légende (anglais) + titre YouTube Shorts |

Source éditable : `drafts/2026-12-05_LastServoPOV/render_lastservo_pov.py` (outils : `pov_kit.py`, `van_kit.py`).

## Concept
- **1re image :** « POV: THE LAST SERVO FOR 400 KM. » + panneau « LAST FUEL FOR 400 KM », le van orange qui arrive, la station-service et son panneau de prix (« $1.99 »), jauge « FUEL » sur E qui clignote.
- **Idée unique :** Caméra fixe : plus le van approche, plus le prix grimpe (1,99 → 4,79 $). Pendant qu'il se gare, encore une hausse : « $4.99 » et « KA-CHING! ». Vue large : la station toute seule au milieu de nulle part.
- **Chute :** « YOU FILL UP ANYWAY. »
- **Objectif :** partages. **CTA unique :** « SEND THIS TO THE MATE WHO SAID 'WE'LL FILL UP LATER' ». Signature : « Eazy88 · free app to track your 88 days ».
- **Sans l'app.** Étiquette : « Illustration · not real prices ». Station sans marque, prix inventés.

## Affirmations
Aucune : prix inventés et signalés comme tels, à l'écran et dans la légende. Signature : app gratuite qui suit les 88 jours (vérifié).

## Contrôles (MP4 final)
- ffprobe : h264 1080x1920 30/1, aac 48000 Hz 2 ch, 8,4 s ✅
- Planche de 18 images : `drafts/2026-12-05_LastServoPOV/qc_contact_sheet.png` ✅ (1re version refaite : la caméra suivait le van et le panneau de prix restait hors champ)
- Titre ≤ y 554 ; chute et CTA ≤ y 800 ; signature y 1296–1360 ✅
- Son : −16,0 LUFS (recalé de −0,8 dB), pic −5,4 dBFS, 0 % sous 150 Hz ✅

## Points non résolus
- **Le son n'a été vérifié que par mesure.** Label « AI-generated content ».
