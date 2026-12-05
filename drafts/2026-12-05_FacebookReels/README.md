# Reels sur la Page Facebook — publication à 18 h 30 (décision de Lucas, 5 déc. 2026)

Pourquoi : la 1re semaine, les vidéos publiées en « vidéo classique » ont fait 0 à 230 impressions et 0 interaction (`analytics/2026-12-05_facebook-page-semaine-1.md`). Facebook diffuse surtout les **Reels** auprès des non-abonnés.
Limite du connecteur : Windsor.ai (`facebook_organic`, action `create_reel`) publie un Reel **immédiatement** ; il ne sait pas le programmer. Donc un rappel automatique (« send_later ») réveille cette session chaque soir à 18 h 30 (Adélaïde) et je publie le Reel du jour.

- Plan : `reels_plan.json` (date, vidéo, lien public, texte). Le statut passe à « published » avec l'identifiant Facebook après chaque publication.
- Les vidéos classiques programmées le 29 nov. et le 5 déc. pour les mêmes soirs ont été supprimées (pas de doublon).
- Accord : Lucas, 5 déc. 2026 (« Fais-le par toi-même »), pour ces 7 Reels. Toute nouvelle publication demande un nouvel accord (règle n° 10).
- Si une publication échoue : ne pas réessayer en boucle, prévenir Lucas avec l'erreur exacte.

## Rappels programmés (tâches « send_later », 18 h 30 Adélaïde = 08:00 UTC)
| Soir | Reel | Tâche |
|---|---|---|
| Sam. 5 déc. | Plage | trig_01Us5kRTazHTJUi6FTg54TH4 |
| Dim. 6 déc. | Raccourci GPS | trig_019szcNfqW39S9Nh3iQC6t9Z |
| Lun. 7 déc. | Preuves du travail spécifié | trig_019dbsjTffN8XXBbv5NTgXSJ |
| Mar. 8 déc. | One more row | trig_012TgfYSjQ8ABMwijiU1jm25 |
| Jeu. 10 déc. | Dernière station-service (ou démo de l'app si le plan est modifié) | trig_01Fs6cJBypysg4L566Bs2mMZ |
| Ven. 11 déc. | Chasse aux fiches de paie | trig_01KrbE4YHY6wX9GUoNW2Zo2n |
| Sam. 12 déc. | Arnaques à la chambre | trig_012Yw4nxEYjn8UDyfGQREZUz |

Toujours programmé sur la Page (non touché) : le post texte 4A « première semaine », dim. 6 déc. à 12 h.
