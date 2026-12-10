# Character Directory

Répertoire universel de personnages de JDR, PWA sans serveur.

## Utilisation

Ouvrir https://foucherp.github.io/character-directory/ en ligne une première fois. Attendre le message de disponibilité hors ligne. Importer le ZIP `personnages.zip` ou un JSON. Nommer le répertoire. Les fiches et portraits restent dans IndexedDB sur cet appareil, jamais envoyés à GitHub. Exporter le ZIP pour sauvegarder ou transférer les données. La suppression des données du navigateur peut effacer les répertoires.

## Format

ZIP contenant `personnages.json` (tableau de personnages avec `nom` ou `name`, `alias` facultatif, `illustration` chemin relatif vers une image, autres champs libres) et les images correspondantes. Un dossier parent dans le ZIP est accepté. ZIP standard stocké ou Deflate, navigateur récent requis.

## Installation

Safari iOS : Partager > Sur l’écran d’accueil. Chrome Android : menu > Installer l’application / Ajouter à l’écran d’accueil. Après installation et import, la consultation ne nécessite pas de connexion.
