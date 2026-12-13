# Agent Workflow Instructions

## 1. Génération directe puis validation par l'utilisateur

Pour chaque nouvelle offre ou demande de lettre de motivation / CV :

- L'agent génère et compile directement les fichiers (`.tex` et `.pdf`) dans le dossier séparé dédié à l'offre (ex: `offres/Nom_Entreprise_Application/`).
- L'agent **affiche toujours directement le texte intégral de la lettre générée dans sa réponse** ainsi que l'aperçu PDF compilé, afin que l'utilisateur puisse lire et valider immédiatement.

## 2. Style et Rédaction des Lettres de Motivation

- **Zéro bullet points (pas de listes à puces)** : Toujours rédiger les lettres de motivation sous forme de paragraphes fluides et continus (jamais de listes à puces dans la lettre ni dans la présentation).
- **Concision et aération** : La lettre doit être concise, directe et aérée (éviter les lettres trop chargées qui énumèrent trop de projets). Privilégier 3 paragraphes courts et percutants (VOUS / MOI / NOUS).
- **Formulation de l'année d'étude** : Écrire simplement **« Actuellement en dernière année du cycle d'ingénieur... »** (ou « 5ème année ») et **ne jamais écrire « 5e »** (ni utiliser d'exposant `\textsuperscript{}`). De même, préférer « premier prix » en toutes lettres plutôt que « 1er ».

## 3. Création dans un dossier séparé

- Chaque candidature est créée dans son propre dossier dédié dans `offres/` (ex: `offres/Nom_Entreprise_Application/`).

## 4. Rigueur, Mise en Page du CV et Respect du Modèle

- **Strictement 1 page A4** : Chaque CV doit tenir intégralement sur **1 seule page** (avec la section `LANGUES` visible en bas).
- **Ordre anti-chronologique obligatoire** : Toujours citer les expériences professionnelles (et formations) dans l'**ordre anti-chronologique** (de la plus récente à la plus ancienne : `Core Engineering Solutions` juil. - août 2026 en premier, puis `Menara Prefa` juil. 2024 en second).
- **Zéro retour à la ligne pour un seul mot (pas de mot orphelin)** : Ne jamais laisser une phrase, un titre ou une puce revenir à la ligne pour un seul mot ou une parenthèse finale (ex: éviter que `MWh/an).`, `d'huile.`, `(ISO 9001).` ou `B2)` passent seuls sur une nouvelle ligne).
- **Sobriété et pertinence (ne pas citer juste pour citer)** : Éviter d'empiler des listes de mots-clés ou d'outils superflus juste pour les citer. Choisir uniquement les éléments pertinents et naturels pour le profil visé.
- **Titre d'en-tête naturel (sans `--` ni `&`)** : Toujours écrire un titre fluide du type `Élève Ingénieur en ... et ...` (ex: `Élève Ingénieur en Électrotechnique et Énergie`), sans utiliser `--` ni `&` dans le titre du CV.
- L'agent ne doit pas modifier la structure de base ni les intitulés des catégories du modèle original (`cv_ats.tex` ou de l'image de référence) à moins que cela ne soit explicitement demandé.

## 5. Single Source of Truth (/kb)

- Toutes les informations (compétences, expériences, formations, projets) doivent être puisées UNIQUEMENT dans les fichiers du dossier `/kb/`. L'agent n'a pas le droit d'inventer ou de modifier les faits sans que le fichier source dans `/kb/` ne soit mis à jour en premier.

## 6. Rendu Final et Organisation

- **Isolation et nommage** : Tout nouveau projet de candidature doit être créé dans son propre sous-dossier au sein de `offres/`. Les fichiers finaux à l'intérieur de ces dossiers doivent obligatoirement être nommés `CV_Achraf_Izelmadene.tex` et `Lettre_Achraf_Izelmadene.tex`.
- **Propreté du dossier** : Tous les fichiers de compilation auxiliaires générés (`.aux`, `.log`, `.out`, `.fls`) doivent être supprimés après compilation afin de ne laisser que le `.tex` et le `.pdf`.
- **Convention des dates** : Les lettres et les CV rédigés en français doivent avoir leurs dates en français (ex: « 1er novembre 2026 » ou « 2 novembre 2026 »).
