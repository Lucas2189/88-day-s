# Semaine du 22 au 27 déc. 2026 (Noël) : plan et vidéos

Préparé le 21 déc. 2026 à la demande de Lucas (« Prepare les video de cette semaine »).
Le bilan chiffré de la semaine 13–19 déc. est **bloqué** (lectures Windsor en pause, voir `analytics/2026-12-21_bilan-semaine-13-19dec_BLOQUE.md`) : ce plan s'appuie donc sur le dernier bilan complet, `analytics/2026-12-12_bilan-semaine-5-11dec.md`.
Publication : Facebook, Instagram et YouTube par Claude chaque soir à 18 h 35 (autorisation permanente du 15 déc., CLAUDE.md règle 10) ; TikTok posté par Lucas (rappel dans son agenda à 18 h 30, label « AI-generated content » à activer).

## Choix de la semaine
- Des **POV humour de 8 à 9 s**, objectif **partages**, un seul CTA de partage (« Send this to… »), sauf mardi.
- **Mardi : le test « conseil en POV court »** décidé par Lucas le 12 déc. Même sujet que le reel conseils de 31 s publié le 11 déc. (arnaques à la location), pour comparer seulement le format : 9,4 s, texte à l'écran, objectif **enregistrements**, CTA « Save this before you pay any bond ».
- **Van** un jour sur deux (mercredi, vendredi, dimanche), en scène lumineuse, van visible dès la 1re image.
- **Argot / culture** : partie 5 de la série « Aussie boss » (samedi, Boxing Day).
- **Noël** toute la semaine (premier Noël en été pour beaucoup de backpackers) ; ordre : conseil → van → auberge → van → culture → van.
- Pas de démo de l'app (toujours bloquée sans enregistrement d'écran réel), pas de fiche de paie.

## Les 6 vidéos
| Jour | Fichier (`exports/`) | Format | Idée | Chute | CTA |
|---|---|---|---|---|---|
| Mar 22 | `2026-12-22_RoomScamPOV/` | conseil POV court (test) | Annonce parfaite, 120 $/semaine près de la plage ; le « propriétaire » : pas de visite (à l'étranger), caution d'abord, photo du passeport ; un « RED FLAG » par message | « Can't inspect it? Don't pay for it. » + « BLOCKED. » (source : Scamwatch) | Save this before you pay any bond |
| Mer 23 | `2026-12-23_FairyLightsPOV/` | van, Noël | Guirlandes de Noël sur le van au coucher du soleil (« TA-DA! ») ; la nuit passe, la batterie descend de 100 % à 0 %, « BZZT… » | « Christmas morning: flat battery. » + « CLICK. CLICK. CLICK. » | the mate who decorated the van |
| Jeu 24 | `2026-12-24_SecretSantaPOV/` | auberge, Noël | Secret Santa à 10 $ : une tong (pied gauche), une spork, un demi-paquet de nouilles, une crème solaire presque vide | « Your gift: your own leftovers. » (boîte « MINE!! DO NOT TOUCH », du frigo de l'auberge) + « …THANKS? » | your hostel crew |
| Ven 25 | `2026-12-25_CallHomePOV/` | van à la plage, jour de Noël | Appel vidéo : ici 13 h, 34 °C ; à la maison 3 h 30, −2 °C, maman à moitié endormie (« …HELLO?? ») | « Mum, at 3:30 am: “Wearing sunscreen?” » + « …AND A HAT? » | someone back home |
| Sam 26 | `2026-12-26_BoxingDayTestPOV/` | culture 5 (« Aussie boss ») | Le patron explique le cricket du Boxing Day : cinq jours, pause déjeuner et thé, sledging, match nul possible ; les « ? » s'empilent | « You, on day 3: still no idea. » (coup de soleil, crème zinc) + « HOWZAT! » | the mate who still doesn't get cricket |
| Dim 27 | `2026-12-27_WhatDayPOV/` | van | Accéléré à la plage : le soleil défile, l'étiquette du jour devine (« MONDAY? FRIDAY? TUESDAY?? SUNDAY?! »), chaque repas = jambon, le jambon rétrécit | « What day is it? Leftover ham day. » + « MORE HAM? » | the mate who lost track of the days |

Chaque dossier contient : le MP4 (`_A.mp4`), la cover (`_Cover.png`) et la légende (`_Caption.txt` : légende TikTok/Instagram + titre YouTube). Les textes Facebook et YouTube (avec le lien App Store) sont dans `drafts/2026-12-05_FacebookReels/reels_plan.json` (statut « planned »).

Planche (1re image et fin de chaque vidéo) : `planche_semaine.png`. Scripts de rendu : `drafts/<date>_<Nom>POV/render_*.py`.

## Contrôle qualité (mesuré sur les MP4 finaux)
| Vidéo | Codec | Durée | Loudness | Pic | Énergie < 150 Hz | Titre / chute |
|---|---|---|---|---|---|---|
| RoomScam | h264 1080×1920 30 fps + aac | 9,4 s | −15,6 LUFS | −4,3 dBTP | 0,1 % | 116 / 120 px |
| FairyLights | idem | 8,6 s | −16,0 | −4,5 | 0 % | 100 / 102 px |
| SecretSanta | idem | 8,6 s | −15,7 | −6,8 | 0,1 % | 100 / 102 px |
| CallHome | idem | 8,6 s | −16,0 | −6,4 | 0 % | 100 / 92 px |
| BoxingDayTest | idem | 8,6 s | −16,0 | −6,4 | 0 % | 96 / 120 px |
| WhatDay | idem | 8,6 s | −16,0 | −5,7 | 0 % | 84 / 114 px |

- Titre lisible dès 0,03 s, première action à 0,3–0,35 s, chute à 4,35 s, CTA à 5,9 s, signature « Eazy88 · free app to track your 88 days » à 6,5 s. Planches de contrôle : `drafts/<date>_<Nom>POV/qc_contact_sheet.png`.
- **Son vérifié par mesure uniquement** (pas d'écoute) : musique et bruitages originaux générés en code (aucun chant de Noël existant). Les sons importants sont aussi écrits à l'écran (WOW, TA-DA!, BZZT…, CLICK, RING…, HOWZAT!, MORE HAM?).
- Visuels : illustrations originales (étiquette « Illustration »), aucune image IA réaliste, aucune marque, pas d'alcool. Les conversations (annonce, messages, appel vidéo) sont des dessins simples, pas des écrans d'application.

## Affirmations
| Affirmation | Où | Source / statut |
|---|---|---|
| Ne payez pas pour un logement que vous ne pouvez pas visiter | RoomScam (chute, légende) | Scamwatch : « Never pay money for a rental property you cannot inspect. » (`references/official-sources/2026-11-17_piece-rates_and_rental-scams_notes.md`) |
| Signaux : prix trop beau, excuses pour éviter la visite, caution ou loyer avant visite, demande de passeport ou de permis | RoomScam (messages, légende) | Scamwatch, même fichier (« an unbelievably low price », « excuses about why you can't inspect », « pay a bond or rent in advance », « licence or passport ») |
| Déjà payé : contacter sa banque tout de suite, signaler sur scamwatch.gov.au | RoomScam (légende) | Scamwatch, même fichier (« Contact your bank or card provider immediately ») |
| 13 h ici = 3 h 30 « à la maison » | CallHome | Calcul : Adélaïde en heure d'été (UTC+10:30) → Europe centrale (UTC+1). Fiction pour une personne, pas une règle générale |
| Un Test se joue sur cinq jours au plus, pauses déjeuner et thé, match nul possible | BoxingDayTest | Règles générales du cricket Test ; aucune équipe, aucun stade, aucun score cité |
| Thong = tong en Australie ; Duck = éliminé à zéro ; Howzat = appel à l'arbitre ; Sledging = provocations sur le terrain | légendes | Sens courants (glossaire, pas de chiffre) |

Aucune statistique, aucun témoignage, aucune affirmation visa. Le prix (120 $/semaine), les messages, les cadeaux, les températures et la batterie sont de la fiction.

## Mesure
- **Test du conseil court (mardi)** : comparer à 72 h et 7 jours RoomScam POV (9,4 s) au reel conseils « Room scams » de 31 s publié le 11 déc. (même sujet) : vues, durée de visionnage moyenne, rétention à 2–3 s, **enregistrements** et partages, sur Instagram, YouTube et TikTok. Possible seulement quand les lectures Windsor reprennent.
- Les 5 POV humour : partages et vues à 72 h, comparés aux POV de même format (van / hors van).

## À décider par Lucas
1. **Lectures Windsor en pause** (4 comptes connectés, l'offre gratuite n'en permet qu'un) : soit l'offre Standard (payante, donc rien sans ton accord), soit déconnecter 3 comptes (ce qui couperait aussi leur publication). Tant que rien ne change, pas de bilan chiffré. On ne sait pas encore si la publication fonctionne toujours : la tâche de mardi 18 h 35 le dira.
2. Tu peux refuser ou faire modifier n'importe quelle vidéo avant son soir de publication.
