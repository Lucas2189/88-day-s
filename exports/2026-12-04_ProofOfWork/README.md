# Eazy88 TikTok — ProofOfWork (version A)

Produit le 4 déc. 2026. **Statut : export final, non publié.** Coût : 0 crédit (rendu local).
Brief : `briefs/2026-12-04_proof-of-work.md`. Sources : `references/official-sources/2026-12-04_home-affairs_proof-of-specified-work_notes.md`.

| Fichier | Contenu |
|---|---|
| `Eazy88_TikTok_ProofOfWork_A.mp4` | 1080×1920, 30 fps, 30,7 s, H.264 + AAC stéréo, voix IA + musique originale, sous-titres incrustés |
| `Eazy88_TikTok_ProofOfWork.srt` | 10 sous-titres, identiques à la voix |
| `Eazy88_TikTok_ProofOfWork_Voiceover.wav` | Voix seule |
| `Eazy88_TikTok_ProofOfWork_Cover.png` | Cover (= 1re image) |
| `Eazy88_TikTok_ProofOfWork_Caption.txt` | Légende (anglais) + titre YouTube Shorts |

Source éditable : `drafts/2026-12-04_ProofOfWork/spec.json` + `vo_lines.json` (`templates/tools/render_reel.py`, voix `af_heart` à vitesse 1,0).

## Concept
- **Pour qui :** backpackers en 417 / 462 qui font leurs jours pour un 2e visa.
- **Accroche (formule #1 « Personne ne t'a dit… ») :** « DOING YOUR 88 DAYS? NOBODY TELLS YOU THIS PART » + « 2ND WHV · 417 / 462 · PROOF OF SPECIFIED WORK ».
- **3 points :** les preuves doivent couvrir toutes les périodes travaillées · ce qu'on peut inclure (liste Home Affairs) · Home Affairs peut contacter les employeurs, donc garder tout au fur et à mesure.
- **Objectif :** enregistrements. **CTA unique :** « Save this, and start your folder today. »
- **Sans écran d'app.** Lien naturel avec Eazy88 (garder ses fiches de paie au même endroit), seulement dans la signature de la légende.
- **Test :** première accroche « nouvelle formule » ; comparer la rétention à 1-2-3 s avec « 120 days » et « How to register ».

## Trois hooks
- **A (utilisé) :** « Doing your 88 days? Nobody tells you this part. »
- **B :** « Watch this before you lose a single payslip. »
- **C :** « Your second visa needs proof of every period you worked. »

## Script (voix = sous-titres)
> Doing your 88 days? Nobody tells you this part. When you apply for your second visa, you need proof of that work. One. The proof must cover all the periods you worked, not just your last job. Two. You can include payslips, bank statements, payment summaries, tax returns and employer references. Paid by the piece? Add your piece rate agreement. Three. Home Affairs might contact your employers to check. So keep it all as you go, not at the end. Save this, and start your folder today.

## Affirmations (pages Home Affairs du 2e visa 417 et 462, lues le 4 déc. 2026)
| Affirmation | Ce que dit la source | Statut |
|---|---|---|
| Il faut prouver le travail spécifié pour le 2e visa | « Provide proof that you have completed 3 months of specified … work » | En vigueur |
| Les preuves doivent couvrir toutes les périodes | « The proof must cover all periods you worked. » | En vigueur |
| Documents qu'on peut inclure | pay slips · Australian bank statements · piece rate agreement · group certificates · payment summaries · tax returns · employer references · signed agreement on lawful deductions | En vigueur |
| Home Affairs peut contacter l'employeur | « We might contact your employer(s) to check your work claims. » | En vigueur |
| 120 jours à partir du 1er mars 2027 (pied de carte) | Page d'inscription, lue le 29 nov. et le 1er déc. | Annoncé, s'applique aux demandes à partir du 1er mars 2027 |
| « Not just your last job », « keep it all as you go » | Reformulation de « all periods » et conseil pratique (pas une règle) | — |

Non dit volontairement : qu'un document « suffit », qu'Eazy88 sert de preuve, le cas du bénévolat (feux, inondations), le 3e visa (pages non relues).

## Contrôles (MP4 final)
- ffprobe : h264 1080x1920 30/1, aac 48000 Hz 2 ch, 30,7 s ✅
- 10 sous-titres, texte identique à la voix ✅
- Planche de 16 images : `drafts/2026-12-04_ProofOfWork/qc_contact_sheet.png` ; contenu au-dessus des sous-titres (bas à y = 1170, sous-titres à y = 1206) ✅
- Son : −16,2 LUFS, pic −4,4 dBFS, 3,3 % sous 150 Hz ✅

## Points non résolus
- **Le son n'a été vérifié que par mesure.** Voix IA : label « AI-generated content ».
