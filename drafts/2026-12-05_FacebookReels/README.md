# Reels sur la Page Facebook — publication à 18 h 30 (décision de Lucas, 5 déc. 2026)

Pourquoi : la 1re semaine, les vidéos publiées en « vidéo classique » ont fait 0 à 230 impressions et 0 interaction (`analytics/2026-12-05_facebook-page-semaine-1.md`). Facebook diffuse surtout les **Reels** auprès des non-abonnés.
Limite du connecteur : Windsor.ai (`facebook_organic`, action `create_reel`) publie un Reel **immédiatement** ; il ne sait pas le programmer. Donc un rappel automatique (« send_later ») réveille cette session chaque soir à 18 h 30 (Adélaïde) et je publie le Reel du jour.

- Plan : `reels_plan.json` (date, vidéo, lien public, texte). Le statut passe à « published » avec l'identifiant Facebook après chaque publication.
- Les vidéos classiques programmées le 29 nov. et le 5 déc. pour les mêmes soirs ont été supprimées (pas de doublon).
- Accord : Lucas, 5 déc. 2026 (« Fais-le par toi-même »), pour ces 7 Reels. Toute nouvelle publication demande un nouvel accord (règle n° 10).
- Si une publication échoue : ne pas réessayer en boucle, prévenir Lucas avec l'erreur exacte.
