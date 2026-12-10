# Character Directory

Répertoire universel de personnages de JDR. Version 0.2.0 : synchronisation des campagnes publiées sur GitHub, sans import ZIP dans l'application.

## Données

`data/campaigns.json` répertorie les campagnes (`id`, `title`, `file`). Chaque `file` pointe vers un tableau JSON de personnages (`nom` ou `name`, `alias` facultatif, `illustration` chemin relatif, autres champs libres). Les images sont stockées à côté du JSON, dans `images/`. Pour Werewolf : `data/werewolf/personnages.json` et `data/werewolf/images/`.

Pour ajouter ou modifier un personnage, modifier les données dans GitHub et ajouter son portrait si nécessaire. Pour ajouter une campagne, créer son dossier et l'enregistrer dans `data/campaigns.json`. Les fichiers publiés sur ce dépôt public sont accessibles publiquement.

## Consultation

Ouvrir https://foucherp.github.io/character-directory/ en ligne. L'application synchronise les données au démarrage, au retour au premier plan et au retour de la connexion. Le bouton Synchroniser permet de relancer la mise à jour. Une copie complète des fiches et portraits est enregistrée dans IndexedDB sur l'appareil. Le service worker met en cache l'application. La suppression des données du navigateur peut effacer cette copie locale.

Installation : Safari iOS > Partager > Sur l'écran d'accueil ; Chrome Android > menu > Installer ou ajouter à l'écran d'accueil.
