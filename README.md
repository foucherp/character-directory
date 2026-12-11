# Character Directory

Répertoire universel de personnages de JDR. Version 0.2.0 : synchronisation des campagnes publiées sur GitHub, sans import ZIP dans l'application.

## Données

`data/campaigns.json` répertorie les campagnes (`id`, `title`, `file`). Chaque `file` pointe vers un tableau JSON de personnages (`nom` ou `name`, `alias` facultatif, `illustration` chemin relatif, autres champs libres). Les images sont stockées à côté du JSON, dans `images/`. Pour Werewolf : `data/werewolf/personnages.json` et `data/werewolf/images/`.

Pour ajouter ou modifier un personnage, modifier les données dans GitHub et ajouter son portrait si nécessaire. Pour ajouter une campagne, créer son dossier et l'enregistrer dans `data/campaigns.json`. Les fichiers publiés sur ce dépôt public sont accessibles publiquement.

## Consultation

Ouvrir https://foucherp.github.io/character-directory/ en ligne. L'application synchronise les données au démarrage, au retour au premier plan et au retour de la connexion. Le bouton Synchroniser permet de relancer la mise à jour. Une copie complète des fiches et portraits est enregistrée dans IndexedDB sur l'appareil. Le service worker met en cache l'application. La suppression des données du navigateur peut effacer cette copie locale.

Installation : Safari iOS > Partager > Sur l'écran d'accueil ; Chrome Android > menu > Installer ou ajouter à l'écran d'accueil.

## Association automatique des portraits (v0.4.2)

Déposer les images dans le dossier `images/` situé à côté du JSON de la campagne. Pour les fiches sans portrait explicite, l'application recherche automatiquement un fichier dont le nom correspond au nom du personnage en minuscules, sans accents, avec des tirets à la place des espaces et de la ponctuation. Extensions acceptées : PNG, JPG, JPEG, WebP, AVIF et GIF. Exemple : `Éléonore` → `eleonore.jpeg`. Une association explicite dans le JSON reste prioritaire. En cas de noms identiques après normalisation, une association explicite est requise. Les portraits trouvés sont stockés localement lors de la synchronisation, sans modification du JSON distant.

## Galerie individuelle (v0.5.3)
La visionneuse ne change jamais de contact. Pour ajouter plusieurs photos, déposer le portrait principal `nellie-grant.jpeg`, puis `nellie-grant-2.jpeg`, `nellie-grant-3.png`, etc., sans sauter de numéro (jusqu'à 30). On peut également déclarer les chemins dans le tableau `photos` du personnage. Les commandes de navigation sont masquées lorsqu'une seule photo est disponible.

## Synchronisation différentielle (0.6.0)
Le workflow Build and publish directory génère data/sync-index.json à chaque déploiement. Configurer Settings > Pages > Source : GitHub Actions. L’index utilise les SHA Git des fichiers et permet de réutiliser les images locales, sans sondage de noms inexistants. Les galeries acceptent des numéros discontinus. La première migration vérifie les empreintes des images déjà enregistrées. Les vérifications automatiques sont espacées de cinq minutes, le bouton de synchronisation reste immédiat. En cas d’échec, la dernière copie valide est conservée.

## Shadowrun
Dans Actions, lancer **Synchroniser Shadowrun** sur main. Le script importe uniquement les fiches et portraits accessibles publiquement depuis Kagami Ren Journal / Supabase, valide les images, enregistre les changements dans data/shadowrun et publie le site. Aucun accès Supabase depuis l'application, aucune exécution programmée. Une erreur d'import interrompt la publication. Le workflow publie lui-même, car les commits effectués avec GITHUB_TOKEN ne déclenchent pas un second workflow push.

## Brouillons hors ligne (0.8.0)
Le bouton + crée un contact, Modifier ouvre l'éditeur. Les changements sont enregistrés dans une base IndexedDB distincte du cache officiel. Exporter les modifications produit une archive ZIP version 1 avec modifications.json et uniquement les nouvelles images, classées par campagne. Chaque opération contient le type, l'identifiant cible, la révision Git de référence, la fiche d'origine et les champs changés. Les brouillons sont conservés après export. Une modification intégrée est reconnue par comparaison des champs et empreintes des photos ; les suppressions restent à confirmer manuellement. Aucun accès d'écriture distant. La suppression des données Safari peut effacer les brouillons : exporter avant de désinstaller. Les modifications Shadowrun validées doivent être préservées lors des futurs imports, par une couche de surcharges à mettre en place avant intégration.
