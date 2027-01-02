# Audit du système marketing Eazy88 (V2, première mission)

Date : samedi 2 janvier 2027 (Adélaïde). Rien n'a été modifié dans le système pendant l'audit.

Repères de lecture : **mesuré** = chiffre lu sur la plateforme ou calculé sur nos fichiers ; **non disponible** = aucune source accessible aujourd'hui ; **objectif** = cible choisie, pas une prévision.

---

## 1. L'essentiel

1. **La production fonctionne. La diffusion et la mesure, non.** 32 vidéos finies couvrent chaque soir jusqu'au 2 février. Mais seul Instagram se publie encore sans toi, et nous n'avons aucun chiffre depuis le 12 décembre.
2. **Le blocage principal est après la vue, pas avant.** En 30 jours (relevé de début décembre), TikTok a donné 19 visites de profil et 4 abonnés, et le profil n'a aucun lien vers l'app. La fiche App Store affiche 2,0/5 sur 4 notes. Publier trois fois plus ne corrige pas cela.
3. **Une solution à 0 AUD existe pour TikTok et YouTube :** l'offre gratuite de Buffer. Elle demande que tu crées un compte et que tu autorises les deux chaînes, une seule fois.
4. **Je déconseille de viser 90 vidéos par mois maintenant.** Le passage à 2 par jour doit dépendre de critères mesurés (section 9).

### Ce que le brief suppose, et ce que l'audit trouve

| Le brief dit | Constat au 2 janvier |
|---|---|
| Publication automatique sur 4 plateformes | Instagram : oui. YouTube : 1 envoi par semaine. Facebook : à l'arrêt depuis le 22 déc. TikTok : toujours à la main |
| Aucune intervention manuelle | Tu postes à la main TikTok, Facebook et presque tous les Shorts |
| Statistiques lues à la demande | En pause : Windsor gratuit lit 1 compte, nous en avons 3 connectés |
| Exigence de « 176 jours » | Inexact : le 3e visa demande 6 mois, soit **179 jours**. Le 2e visa passe de 88 à **120 jours** pour les demandes concernées à partir du 1er mars 2027 (notes officielles du 24 et du 29 nov.) |

---

## 2. Évaluation du système actuel

| Domaine | État | Preuve |
|---|---|---|
| Production vidéo par code | Solide | 79 vidéos finales ; rendu mesuré à 23 s pour une vidéo de 11 s |
| Publication Instagram | Fiable, parfois en retard | 26 soirs sur 26 du 5 déc. au 1er janv. (rien n'était prévu les 20 et 21 déc.) ; 5 retards de plus de 20 min, jusqu'à 18 h |
| Publication YouTube | Dégradée | 23 sur 26 ; limite Windsor passée de 1 par jour à 1 par semaine (vue le 30 déc.) |
| Publication Facebook | À l'arrêt | 18 confirmées sur 26 ; connexion coupée après un changement de mot de passe |
| Publication TikTok | Manuelle | 7 confirmées sur 26 ; les autres ont peut-être été postées, mais rien ne le prouve |
| Statistiques | Arrêtées | Aucune lecture depuis le 12 déc. ; aucune vue enregistrée pour les Reels publiés depuis dans `content-tracker.csv` |
| Programmation | Fragile | Une tâche réveille cette session à 18 h 35 ; si une autorisation est demandée et que tu n'es pas là, tout attend |
| Gestion des erreurs | Partielle | Je vérifie l'historique avant tout nouvel essai (aucun doublon créé), mais à la main, sans journal d'erreurs ni alerte |
| Code | Utilisable, peu protégé | 79 fichiers Python et 31 JavaScript, aucun test automatique ; quelques outils d'assemblage ne sont pas sauvegardés dans le dépôt |
| Dépôt GitHub | Public | Nécessaire aujourd'hui pour les liens vidéo. Effet secondaire : nos stratégies et ce rapport sont lisibles par tous |

**Au total : 74 publications confirmées sur 104 attendues, soit 71 %.**

### La chaîne de production

1. **Idée et script**, avec vérification des faits sur les sources officielles.
2. **Scène codée** en SVG (`templates/tools/short_kit/`) : décors, personnages, textes animés.
3. **Voix** générée par IA et sous-titres calés sur ses temps ; musique et effets originaux créés par code.
4. **Rendu** image par image dans Chromium, puis assemblage en 1080×1920, 30 images/s.
5. **Contrôles** : format, durée, volume, basses, textes dans la zone sûre, planche d'images relue.
6. **Fichiers finaux** dans `exports/`, puis publication par Windsor et suivi dans le tableau.

Le temps de calcul n'est pas une limite. Les vraies limites sont l'écriture, la vérification des faits, la relecture visuelle et ton quota Claude, que tu as déjà atteint une fois.

---

## 3. Performance des 30 derniers jours

**Les chiffres accessibles couvrent 8 vidéos, publiées du 4 au 11 décembre et lues le 12.** Tout ce qui suit le 12 décembre est **non disponible**, pas nul.

| Plateforme | Mesuré | Médiane | Meilleur | Plus faible |
|---|---|---|---|---|
| TikTok (9 POV, portée, nov.–déc.) | 5 682 | 616 | 819, raccourci GPS | 544, « Just one more row » |
| Instagram (8 Reels, vues) | 3 842 | 145 | 1 557, argot du patron | 46, preuve de travail |
| YouTube (6 Shorts, vues) | 1 915 | 173 | 1 209, plage | 4, preuve de travail |
| Facebook (8 Reels, impressions) | 285 | 19 | 86, station-service | 1 |

Ce que ces chiffres montrent :

- **L'humour retient, les conseils longs perdent le public.** Les conseils de 31 s sont regardés 2,3 à 3,4 s. Sur TikTok, 12,7 % des spectateurs finissaient le POV du parking, contre 0 à 3 % pour les vidéos conseils.
- **Le CTA « commentez » a donné 0 commentaire.**
- **TikTok plafonne entre 544 et 819**, quel que soit le sujet du POV. Une hausse de volume ne lève pas ce plafond à elle seule.
- **Le public est le bon :** 75 à 93 % des spectateurs des POV étaient en Australie.
- **Le tunnel casse au profil :** 19 visites, soit environ 2,4 pour 1 000 vues, et 4 abonnés. Aucun clic n'est possible : le profil TikTok n'a pas de lien.

**Non disponible :** tout chiffre après le 12 déc., portée hors abonnés, courbe de rétention, installations par source, utilisateurs actifs.

**Mise en garde :** un seul post par idée. Les écarts sont des signaux, pas des preuves.

---

## 4. Qualité des dernières vidéos

J'ai examiné 6 images de chacune des 8 vidéos publiées du 25 décembre au 1er janvier. Le son n'est vérifié que par mesure.

**Technique : conforme.** 8 sur 8 en 1080×1920, 30 images/s, volume entre −16,0 et −17,0 LUFS.

**Création : trop répétitive et inégale.**

| Défaut | Détail |
|---|---|
| Écran sous-utilisé | L'image s'arrête vers les deux tiers de l'écran ; le tiers bas est noir. Sur les 4 vidéos mesurées, 49 à 63 % des lignes sont vides |
| Même structure 8 fois de suite | Même fond, même titre en haut, même bande illustrée, même durée de 8,6 s |
| Trou au milieu | Vers 4,3 s, le titre disparaît et le haut de l'écran reste vide |
| Flèche qui touche le titre | L'icône du CTA chevauche la dernière ligne. **Mon contrôle qualité ne l'a pas vu :** il vérifie la zone sûre, pas les chevauchements |
| Première image faible | « Group chat » du 30 déc. démarre sur un écran presque noir, sans illustration |
| Marque discrète | La signature Eazy88 n'apparaît qu'à la toute fin, en petit |

**Ce qui marche :** titres lisibles sans le son dès la première image, blagues compréhensibles, palette cohérente.

**Les 30 vidéos à partir du 4 janvier sont nettement meilleures :** plein écran (20 % de lignes vides), couleurs variées, personnages récurrents dont l'araignée Kevin, formats différents (quiz, classement, vrai ou faux). Deux réserves : la mention « Check Home Affairs » est petite (23 px) sur les vidéos visa, et aucune vidéo ne montre la vraie app.

Les vidéos de ce soir et de demain utilisent encore l'ancien modèle et ont le même défaut de flèche.

---

## 5. Les cinq plus grandes faiblesses

1. **La publication dépend de toi et de moi chaque soir.** Trois plateformes sur quatre demandent un geste manuel, et la quatrième attend parfois une autorisation.
2. **Nous produisons à l'aveugle depuis 21 jours.** Les 30 vidéos de janvier ont été choisies sans connaître les résultats des posts publiés depuis le 12 décembre.
3. **La conversion n'est ni équipée ni mesurée.** Note de 2,0/5, aucun lien suivi par plateforme, aucune démo réelle de l'app. Le site propose encore un lien Google Play qui répond « page introuvable ».
4. **Le contenu est loin du mix demandé, et identique partout.**

| | Objectif | Publié (50) | À venir (32) |
|---|---|---|---|
| Humour, argot, quiz, van | 30 % | 70 % | 59 % |
| Conseils, visa, argent | 30 % | 18 % | 37 % |
| Emploi régional | 20 % | aucune série dédiée | aucune série dédiée ; 4 vidéos sur le travail, comptées dans les conseils |
| App | 10 % | 10 % | 3 % |
| Actualités | 10 % | 2 % | 0 % |

   La légende Instagram reprend celle de Facebook sur les 58 publications du plan.

5. **Les contrôles laissent passer des défauts visibles.** Pas de test de chevauchement, de zone vide, de taille minimale de texte ni de ressemblance entre vidéos.

---

## 6. Les cinq améliorations à plus fort impact

### 1. Buffer gratuit pour TikTok et YouTube, puis Instagram
- **Offre gratuite :** 0 $, 3 chaînes, 10 posts programmés par chaîne, statistiques sur 30 jours ([tarifs](https://buffer.com/pricing)).
- **Label IA prévu** pour TikTok, YouTube et Instagram ; Buffer documente la [publication automatique sur TikTok](https://support.buffer.com/articles/using-tiktok-with-buffer-oGEroY9Of2).
- **Effet :** environ 10 jours programmés d'avance. Un soir sans toi ni moi ne fait plus rater une publication.
- **À confirmer par un vrai test :** que le post TikTok sort bien en public, avec le label, depuis ton compte personnel.

### 2. Réparer le chemin vers l'App Store
- Demander une note aux utilisateurs satisfaits, au bon moment dans l'app (par exemple après une fiche de paie enregistrée).
- Ajouter un sous-titre et des mots-clés à la fiche ; retirer « visa-eligible jobs » et les sections sans annonces.
- Créer un [lien de campagne Apple](https://developer.apple.com/help/app-store-connect-analytics/acquisition/campaign-links/) par plateforme. Apple affiche les résultats après 24 h et à partir de 5.
- Retirer le lien Google Play du site.

### 3. Retrouver les chiffres
- Garder **un seul** compte sur Windsor : la lecture devrait alors reprendre.
- Lire le reste dans Buffer.
- Une fois par semaine, tu m'envoies 3 captures : TikTok Studio, profil Instagram, App Store Connect.

### 4. Rééquilibrer le contenu, sans jeter le stock
- Ajouter une série « emploi régional » fondée sur les sources officielles (saisons, droits, salaires), sans jamais annoncer d'offre.
- Ajouter une actualité vérifiée par semaine.
- Lancer les carrousels : Windsor sait déjà les publier sur Instagram.
- Écrire une légende propre à chaque plateforme.

### 5. Renforcer le contrôle qualité
- Abandonner l'ancien modèle après le 3 janvier et corriger la flèche.
- Ajouter quatre contrôles : chevauchement, zone vide, texte trop petit, vidéo trop proche d'une autre.
- Sauvegarder dans le dépôt les outils qui n'y sont pas, avec un test de rendu.

**Point de conformité TikTok.** TikTok demande d'activer [« Your brand »](https://support.tiktok.com/en/business-and-creator/creator-and-business-accounts/promoting-a-brand-product-or-service) quand on fait la promotion de sa propre entreprise, et indique que cela ne réduit pas la diffusion. Nos vidéos finissent par « free app to track your 88 days » : je recommande de l'activer. Buffer le permet.

---

## 7. Architecture proposée

| Plateforme | Aujourd'hui | Étape 1 (semaine 1) | Étape 2 (si l'étape 1 est stable) |
|---|---|---|---|
| TikTok | À la main | Buffer | Buffer |
| YouTube | Windsor 1 par semaine, sinon à la main | Buffer | Buffer |
| Instagram | Windsor | Windsor, **inchangé** | Buffer, programmé d'avance |
| Facebook | À la main | À la main ou en pause | Windsor (son seul compte) |

- **Pourquoi Facebook reste sur Windsor :** la documentation de Buffer ne montre pas de label IA pour Facebook ; Windsor l'a.
- **Ce qu'il faudra débrancher :** TikTok et YouTube sur Windsor, mais seulement une fois Buffer vérifié. Windsor ne publie pas correctement sur TikTok et n'accepte plus qu'un Short par semaine.
- **Retour en arrière :** le plan et les textes restent dans nos fichiers. Si Buffer échoue, on revient à la méthode actuelle le jour même.
- **Picsart :** aucun rôle pour l'instant. Aucun compte social n'y est relié et chaque publication demande ta confirmation. Solde : 5 crédits gratuits, aucun utilisé.

---

## 8. Plan sur 7 jours (J1 = jour de ton accord)

| Jour | Claude | Toi |
|---|---|---|
| J1 | Corriger la flèche ; sauvegarder les outils dans le dépôt | Créer le compte Buffer gratuit, relier TikTok et YouTube, connecter Buffer à Claude |
| J2 | Programmer **un** post test TikTok et YouTube ; vérifier public, label IA, qualité | Regarder le post TikTok sur ton téléphone |
| J3 | Si le test passe : programmer les 9 jours suivants | Ne laisser qu'Instagram sur Windsor |
| J4 | Relire les chiffres, remplir le suivi, établir la référence | Créer les 4 liens de campagne dans App Store Connect |
| J5 | Ajouter les quatre contrôles qualité ; écrire les légendes par plateforme | – |
| J6 | Produire le premier carrousel et 2 vidéos « emploi régional » | Valider le style du carrousel |
| J7 | Premier rapport du dimanche ; décision sur l'étape 2 | Lire le rapport, répondre aux décisions |

La publication quotidienne continue pendant tout le plan.

---

## 9. Stratégie sur 30 jours

| Période | Volume | Priorité |
|---|---|---|
| Jours 1–7 | 1 vidéo par jour (stock prêt) | Automatiser, mesurer |
| Jours 8–14 | 1 par jour, plus 3 carrousels ; 2e vidéo **seulement** si les critères sont remplis | Emploi régional et actualités |
| Jours 15–30 | 1 à 2 par jour | Garder les formats gagnants, arrêter les perdants |

**Critères pour passer à 2 par jour, tous nécessaires :**
1. Au moins 95 % des publications confirmées à l'heure pendant 7 jours.
2. Chiffres à 7 jours disponibles pour chaque vidéo.
3. Médiane TikTok d'au moins 616 et durée regardée stable.
4. Quota Claude suffisant après une semaine complète.

À 2 par jour, les 10 places de Buffer couvrent 5 jours ; à 3 par jour, à peine plus de 3. Le rythme de 3 par jour demanderait donc plusieurs remplissages par semaine.

**Tests, un par semaine, au moins 4 vidéos de chaque côté :**

| Semaine | Comparaison | Mesure |
|---|---|---|
| 1 | Nouveau modèle plein écran contre ancien modèle | Durée regardée, portée |
| 2 | Quiz contre POV | Durée regardée, partages |
| 3 | CTA « envoie à un ami » contre « enregistre » | Partages, enregistrements |
| 4 | 18 h 35 contre midi | Portée à 72 h |

**Objectifs à 30 jours (pas des prévisions) :**

| Indicateur | Référence | Objectif |
|---|---|---|
| Publications confirmées | 71 % | 95 % |
| Vidéos avec chiffres à 7 jours | 0 depuis le 12 déc. | 100 % |
| Visites de profil TikTok sur 30 jours | 19 | 45 (30 vidéos à 600 vues, au taux actuel de 2,4 pour 1 000) |
| Clics App Store suivis | 0, non mesurable | Mesurables par plateforme |
| Note App Store | 2,0 sur 4 notes | Plus de notes réelles, sans incitation |

**Trial Reels :** indisponibles pour ce compte selon ton brief. En attendant, les tests se font sur des vidéos différentes, jamais sur des doublons. Buffer documente cette option pour plus tard.

---

## 10. Coût mensuel

| Poste | Coût supplémentaire |
|---|---|
| Windsor gratuit, Buffer gratuit, GitHub, voix et musique par code | 0 AUD |
| Picsart (gratuit, sans crédit utilisé) | 0 AUD |
| **Total supplémentaire** | **0 AUD** |

Ton abonnement Claude existe déjà. Le risque est le quota, pas le prix. Options payantes écartées : Windsor Basic (19 à 23 $ US par mois) et Buffer Essentials (6 $ par chaîne).

**Stockage :** à 90 vidéos par mois, le dépôt grossirait d'environ 250 Mo par mois ; il pèse déjà 389 Mo. Il faudrait déplacer les vidéos ailleurs d'ici deux à trois mois.

---

## 11. Limites, données manquantes et autorisations

**Limites**
- Tarifs et limites gratuites de Windsor et de Buffer : ils peuvent changer, comme Windsor vient de le faire.
- Buffer ne fournit ni courbe de rétention ni visites de profil.
- La lecture des statistiques Buffer depuis Claude reste à tester ; elle peut exiger une clé personnelle, à saisir dans un formulaire sécurisé, jamais dans le chat.
- « Zéro intervention quotidienne » n'est réaliste qu'après l'étape 1, et « 30 minutes par semaine » qu'après l'étape 2.

**Données manquantes**
- As-tu posté TikTok et Facebook du 22 au 26 décembre, puis TikTok, YouTube et Facebook du 30 décembre au 1er janvier ?
- Installations et utilisateurs actifs (App Store Connect, statistiques de l'app).
- Un enregistrement d'écran réel de l'app, sans lequel les 10 % de démos restent impossibles.
- L'app gère-t-elle déjà le passage à 120 jours au 1er mars ?

**Autorisations**
- Créer et relier Buffer (toi seul peux le faire).
- Passer la session en mode **Auto**, pour que la publication n'attende plus une validation.
- Reconnecter Facebook à Windsor à l'étape 2.

---

## 12. Décisions à prendre

| # | Décision | Ma recommandation |
|---|---|---|
| 1 | Ajouter Buffer gratuit pour TikTok et YouTube | **Oui** |
| 2 | Rythme | **1 par jour** jusqu'aux critères de la section 9 |
| 3 | Images | Garder les illustrations, ajouter la vraie app et des plans filmés par toi, sans visage. Pas de banque d'images : nos règles actuelles l'excluent et l'effet « générique » est celui que tu veux éviter |
| 4 | Label « Your brand » sur TikTok | **Oui** |

### Réponses de Lucas (2 janvier)
1. **Non** : pas de Buffer. L'architecture des sections 6.1 et 7 n'est pas appliquée.
2. **2 à 3 posts par jour.** Démarrage à 2 par jour le 4 janvier.
3. Lucas enverra les enregistrements et les plans filmés plus tard.
4. **Oui** au label « Your brand ».
