# Reels Facebook et Instagram — publication à 18 h 30 (décisions de Lucas, 5 déc. 2026)

**Instagram ajouté le 5 déc.** (« Oui fais-le à partir de ce soir ») : même vidéo, légende `instagram_caption` (sans lien, Instagram ne les rend pas cliquables), label IA d'Instagram activé (`is_ai_generated`). Compte Windsor `instagram` 17841477680092522 (eazy88llc). Lucas ne poste plus Instagram à la main.

**YouTube ajouté le 5 déc.** (« Oui ») : Short mis en ligne en public après Facebook et Instagram (`upload_video`, compte Windsor `youtube` 155328, chaîne Eazy88), titre `youtube_title`, description `youtube_description` (avec le lien App Store), `made_for_kids` = false. Le quota YouTube de Windsor est partagé et se remet à zéro à minuit heure du Pacifique (18 h 30 à Adélaïde) : s'il est épuisé, prévenir Lucas. Lucas ne poste plus que TikTok.
**Limite constatée le 9 déc. :** Windsor n'accepte qu'**une mise en ligne YouTube par jour** pour notre équipe, et le compteur repart à minuit heure du Pacifique (18 h 30 à Adélaïde en été). Donc un Short au maximum entre 18 h 30 et 18 h 30 le lendemain : ne jamais en publier un avant 18 h 30 si celui de la veille a été mis en ligne après 18 h 30.

Pourquoi : la 1re semaine, les vidéos publiées en « vidéo classique » ont fait 0 à 230 impressions et 0 interaction (`analytics/2026-12-05_facebook-page-semaine-1.md`). Facebook diffuse surtout les **Reels** auprès des non-abonnés.
Limite du connecteur : Windsor.ai (`facebook_organic`, action `create_reel`) publie un Reel **immédiatement** ; il ne sait pas le programmer. Donc un rappel automatique (« send_later ») réveille cette session chaque soir à 18 h 30 (Adélaïde) et je publie le Reel du jour.

- Plan : `reels_plan.json` (date, vidéo, lien public, texte). Le statut passe à « published » avec l'identifiant Facebook après chaque publication.
- Les vidéos classiques programmées le 29 nov. et le 5 déc. pour les mêmes soirs ont été supprimées (pas de doublon).
- Accord : Lucas, 5 déc. 2026 (« Fais-le par toi-même »), pour ces 7 Reels. Toute nouvelle publication demande un nouvel accord (règle n° 10).
- Si une publication échoue : ne pas réessayer en boucle (un seul nouvel essai au plus, par exemple après une erreur 429 de GitHub comme le 8 déc.), prévenir Lucas avec l'erreur exacte.

## Rappels programmés (tâches « send_later », 18 h 30 Adélaïde = 08:00 UTC ; à partir du 13 déc. : 18 h 35 = 08:05 UTC, les trois plateformes d'un coup)
| Soir | Reel | Tâche |
|---|---|---|
| Sam. 5 déc. | Plage | trig_01Us5kRTazHTJUi6FTg54TH4 |
| Dim. 6 déc. | Raccourci GPS | trig_019szcNfqW39S9Nh3iQC6t9Z |
| Lun. 7 déc. | Preuves du travail spécifié | trig_019dbsjTffN8XXBbv5NTgXSJ |
| Mar. 8 déc. | One more row | trig_012TgfYSjQ8ABMwijiU1jm25 |
| Mer. 9 déc. | Dernière station-service : Facebook et Instagram publiés à 17 h 25 à la demande de Lucas ; YouTube à 18 h 35 | trig_01FFU9kuWoVedmbfYbXezDSZ (YouTube seul) |
| Jeu. 10 déc. | Chasse aux fiches de paie : Facebook et Instagram publiés à 16 h 47 à la demande de Lucas ; YouTube à 18 h 35 | trig_01Fs6cJBypysg4L566Bs2mMZ (YouTube seul) |
| Ven. 11 déc. | Arnaques à la chambre : Facebook et Instagram publiés à 16 h 47 à la demande de Lucas ; YouTube à 18 h 35 | trig_01KrbE4YHY6wX9GUoNW2Zo2n (YouTube seul) |
| Sam. 12 déc. | Nouvelle vidéo « bring a plate » (argot, épisode 2), validée par Lucas : Facebook et Instagram à 16 h 57 ; YouTube à 20 h 25 (rappel arrivé en retard après un redémarrage de la session) | trig_012Yw4nxEYjn8UDyfGQREZUz (réactivée, YouTube seul) |
| Dim. 13 déc. | « 3 songs » (van), validée le 12 déc. (« Oui, les 7 ») · Facebook, Instagram et YouTube à 18 h 35 | trig_018v8KtFghzbRYumJAth5ZaH |
| Lun. 14 déc. | « Rained off » (ferme) · 18 h 35 | trig_01CgymGmVA6Vh3XCM2tCFJGr |
| Mar. 15 déc. | « Road train » (van) · 18 h 35 | trig_011isPCzQUwfygT3u9MU8XnV |
| Mer. 16 déc. | « Flat out » (argot 3) · 18 h 35 | trig_01DUxgP74UAVcfyvYSw2LGFM |
| Jeu. 17 déc. | « Huntsman » (van) · 18 h 35 | trig_01DQ8ByUDFacSFfKX3qf4qPT |
| Ven. 18 déc. | « Advent melt » (van, Noël) · 18 h 35 | trig_01NND8i3ZSkapXbm45XkZDKu |
| Sam. 19 déc. | « Chrissie lunch » (argot 4, Noël) · 18 h 35 | trig_01LkpoodzAvpP3XyuaJi1tWX |
| Mar. 22 déc. | « Room scam » (test du conseil en POV court, objectif enregistrements) · autorisation permanente du 15 déc. · 18 h 35 | trig_01NZmmSBKBwHeo8jnjdrZxWC |
| Mer. 23 déc. | « Fairy lights » (van, Noël) · 18 h 35 | trig_01S2J6GLbvtrQakaXySug2f2 |
| Jeu. 24 déc. | « Secret Santa » (auberge, Noël) · 18 h 35 | trig_01RW2hxQBEpvLs1BevhfqD4d |
| Ven. 25 déc. | « Call home » (van à la plage, jour de Noël) · 18 h 35 | trig_01BhK8n8iYiSqvyvMKaJTGAQ |
| Sam. 26 déc. | « Boxing Day Test » (culture 5) · 18 h 35 | trig_01S1friaQPYgVLBLqTq3HrCR |
| Dim. 27 déc. | « What day » (van) · 18 h 35 | trig_01Bicsrbmcu3j18kpMzxqYqe |
| Lun. 28 déc. | « Shade chase » (van, plage) · Facebook à la main tant que le compte Windsor est inactif · 18 h 35 | trig_018sV7hqaBHQnFekSeCB1SCw |
| Mar. 29 déc. | « NYE bunk » (auberge, Nouvel An) · 18 h 35 | trig_01VbShrtqqH3g5w548qhigxT |
| Mer. 30 déc. | « NYE plan » (discussion de groupe) · 18 h 35 | trig_01W8uTWYPfL4X3YLqZcG6tX8 |
| Jeu. 31 déc. | « Midnight » (van, nuit du Nouvel An) · 18 h 35 | trig_01L9zxTJKsF2YNMEbJmhpPXW |
| Ven. 1er janv. | « Resolutions » (carnet, objectif commentaires) · 18 h 35 | trig_01AcV93gowviKVAxxwzkM4As |
| Sam. 2 janv. | « Cactus » (argot 6) · 18 h 35 | trig_01FENTDkoKYLB7WcJgdMD2QS |
| Dim. 3 janv. | « Sand » (van, plage) · 18 h 35 | trig_01Bdn3z2iGTLxkr3Hxe7izXw |

Décalage du 9 déc. : Lucas a demandé à 17 h 20 de publier tout de suite (« Fait les post maintenant attend pas 18h »), puis a choisi « la vidéo de jeudi » ; les deux vidéos suivantes avancent d'un jour.

Toujours programmé sur la Page (non touché) : le post texte 4A « première semaine », dim. 6 déc. à 12 h.
