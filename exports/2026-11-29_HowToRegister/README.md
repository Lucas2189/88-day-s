# Eazy88 TikTok — HowToRegister (version A)

Produit le 29 nov. 2026. **Statut : export final, non publié.** Coût : 0 crédit (rendu local). Prévu le mer. 2 déc. 2026 à 18 h 30 (agenda).
Brief : `briefs/2026-11-29_how-to-register.md`. Sources : `references/official-sources/2026-11-29_home-affairs_whm-registration-invitation_notes.md`.
Suite de « 88 days becomes 120 days » (`exports/2026-11-25_RulesChange120/`), qui annonçait les inscriptions du 1er déc.

| Fichier | Contenu |
|---|---|
| `Eazy88_TikTok_HowToRegister_A.mp4` | 1080×1920, 30 fps, 39,9 s, H.264 + AAC stéréo, voix IA + musique originale, sous-titres incrustés |
| `Eazy88_TikTok_HowToRegister.srt` | 15 sous-titres, identiques à la voix |
| `Eazy88_TikTok_HowToRegister_Voiceover.wav` | Voix seule |
| `Eazy88_TikTok_HowToRegister_Cover.png` | Cover (= 1re image) |
| `Eazy88_TikTok_HowToRegister_Caption.txt` | Légende (anglais) + titre YouTube Shorts |

Source éditable : `drafts/2026-11-29_HowToRegister/spec.json` + `vo_lines.json` (rendu avec `templates/tools/render_reel.py`, voix Kokoro `af_heart` à vitesse 1,0).

## Concept
- **Pour qui :** backpackers en 417 / 462 qui visent un 2e ou un 3e visa et ne déposeront pas leur demande avant le 28 févr. 2027.
- **1re image :** « 2ND OR 3RD WHV? HOW TO REGISTER FOR AN INVITATION » + « 417 / 462 · REGISTRATIONS OPEN 1 DEC 2026 ».
- **4 cartes :** 1. ImmiAccount → New application → Visa pre-application registration · 2. le bon formulaire (417/462, 2e/3e), une seule inscription · 3. passeport + Visa Grant Number, 25 AUD, un brouillon ne compte pas · 4. sélection au hasard, tirages des 18 janv. et 15 févr., demande à partir du 1er mars (12 mois), et la voie directe pour ceux qui déposent avant le 28 févr.
- **Objectif :** enregistrements. **CTA unique :** « Save this for when you register. »
- **Sans l'app.** Aucun écran d'ImmiAccount (nous n'en avons pas de vrai) : cartes graphiques uniquement.

## Trois hooks
- **A (utilisé) :** « Second or third working holiday visa after February? You'll need an invitation. Here's how to register. »
- **B (ouverture alternative, non rendue) :** « Registrations for your second or third visa are open. Here's how in 30 seconds. »
- **C :** « Don't register twice. Here's how to register for a second or third visa, the right way. »
Version B à tester seulement dans TikTok Ads Manager, avec ton accord et un budget validé.

## Script (voix = sous-titres)
> Second or third working holiday visa after February? You'll need an invitation. Here's how to register. One. In ImmiAccount, choose New application, then Visa pre-application registration. Two. Pick the right form: 417 or 462, second or third visa. Register once only: duplicates cancel all of them. Three. Have your passport and Visa Grant Number ready. Pay the 25-dollar fee and submit. A draft doesn't count. Selection is random. If invited, you apply from 1 March. Days done and lodging by 28 February? You can still apply directly. Save this for when you register.

## Affirmations (toutes : page d'inscription Home Affairs, lue le 29 nov. 2026)
| Affirmation | Ce que dit la source | Statut |
|---|---|---|
| Invitation obligatoire pour un 2e ou 3e visa (417 / 462) à partir du 1er mars 2027, sauf passeport britannique | « From 1 March 2027, people applying for a second or third WHM visa must register, be selected and receive an invitation before they can apply, unless they hold a UK passport. » | Lois en vigueur depuis le 28 nov. 2026 ; s'applique aux demandes à partir du 1er mars 2027 |
| Inscriptions ouvertes le 1er déc. 2026 | « Registrations opened on 1 December 2026 and close on 30 June 2027 » | À reconfirmer le 1er déc. |
| ImmiAccount → New application → Visa pre-application registration | Section « How to register in ImmiAccount » | Publié |
| 4 formulaires : 417 / 462 × 2e / 3e ; pas celui du 1er visa 462 | Section « Choose the correct registration form » | Publié |
| Une seule inscription par catégorie ; les doublons invalident toutes les inscriptions | « Multiple registrations in the same category will invalidate all registrations in that category. » | Publié |
| Passeport + Visa Grant Number (VGN) du visa WHM précédent | Section « Before you register » | Publié |
| Frais de 25 AUD, non remboursables | « paying the AUD25 registration fee » ; « non-refundable, even if you are not selected » | Publié |
| Un brouillon n'est pas une inscription | « Saving a draft does not submit your registration » | Publié |
| Sélection au hasard ; tirages le 18 janv. et le 15 févr. 2027 | « selection is random » ; tableau des tirages | Publié (dates de mars à juin à confirmer) |
| Invités : demande à partir du 1er mars 2027, dans les 12 mois | Sections « If you are selected » | Publié |
| Specified work terminé + demande valide au plus tard le 28 févr. 2027 (23 h 59 AEDT) = demande directe | Section « Transitional arrangements » | Transitoire |
| Une invitation ne garantit pas le visa | « An invitation is not a visa grant » | Publié |

Non dit volontairement : le nombre de places, les détails sur le visa en cours (pas de prolongation par l'inscription), les âges, les autres conditions d'éligibilité.

## Contrôles (MP4 final)
- ffprobe : h264 1080x1920 30/1, aac 48000 Hz 2 ch, 39,9 s ✅
- 15 sous-titres, texte identique à la voix, 3,7 s maximum à l'écran ✅
- Planche de 16 images : `drafts/2026-11-29_HowToRegister/qc_contact_sheet.png` ; contenu au-dessus des sous-titres (bas à y = 1170, sous-titres à partir de y = 1206) ✅
- Surlignages orange gardés sur une seule ligne (espaces insécables) : un passage coupé en deux inversait les couleurs ✅
- Son : −16,1 LUFS, pic −4,4 dBFS, 2,8 % sous 150 Hz ✅
- Orthographe, dates et montants relus contre la page officielle ✅

## Points non résolus
- **Le son n'a été vérifié que par mesure.** Voix IA : laisser le label « AI-generated content » activé.
- **Revérifier immi.homeaffairs.gov.au le 1er déc.** (rappel déjà dans l'agenda à 10 h) : la page parle des inscriptions au passé alors qu'elle a été lue le 29 nov. ; confirmer que le formulaire est bien en ligne avant de publier.
