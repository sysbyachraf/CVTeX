---
description: Règles strictes pour la génération, l'affichage et le style des lettres de motivation et CV.
---

# Règles de Génération et Style des Lettres de Motivation

1. **Génération directe et affichage complet** :
   - Toujours générer et compiler directement le `.tex` et le `.pdf` dans `offres/<Nom_Entreprise>_Application/`.
   - Toujours afficher directement la lettre générée (texte complet dans le chat + aperçu visuel du PDF compilé) pour que l'utilisateur valide.
2. **Pas de bullet points** :
   - Ne JAMAIS utiliser de listes à puces (bullet points) dans une lettre de motivation. Rédiger exclusivement en paragraphes fluides.
3. **Lettre concise et aérée (2 projets max)** :
   - Éviter les lettres trop chargées ou trop longues. Sélectionner au **maximum 2 projets** pertinents pour l'offre dans des paragraphes courts et lisibles.
   - Garder un objet sobre et court (ex: `Candidature à un Stage de Fin d'Études (PFE)`).
4. **Formulation de l'année d'étude (Pas de « 5e »)** :
   - Ne jamais écrire « 5e ». Écrire simplement **« Actuellement en dernière année du cycle d'ingénieur... »** (ou « 5ème année »). Écrire « premier prix » en toutes lettres plutôt que « 1er ».

# Règles Strictes de Mise en Page et Rédaction des CV

1. **Strictement 1 page A4** :
   - Le CV compilé doit toujours tenir sur **exactement 1 page** (vérifier visuellement que la rubrique `LANGUES` en bas de page est présente et complète).
2. **Ordre anti-chronologique obligatoire pour les expériences** :
   - Toujours présenter les expériences de la plus récente à la plus ancienne (`Core Engineering Solutions` juil. - août 2026 d'abord, puis `Menara Prefa` juil. 2024 ensuite).
3. **Zéro retour à la ligne pour un seul mot (pas de mot orphelin)** :
   - Ne jamais laisser un seul mot (ou une fin de parenthèse comme `MWh/an).`, `d'huile.`, `(ISO 9001).`, `B2)`) passer à la ligne suivante tout seul. Ajuster la formulation pour que chaque puce tienne proprement sur sa ligne.
4. **Ne pas citer juste pour citer** :
   - Ne pas alourdir les phrases ou les listes de compétences/modules avec une accumulation artificielle de mots-clés. Rester concis, naturel et pertinent.
5. **Titre du CV naturel (sans `--` ni `&`)** :
   - Dans l'en-tête du CV (notamment `\cvheader{...}` en 2 colonnes), toujours rédiger un titre fluide de la forme `Élève Ingénieur en ... et ...` (ex: `Élève Ingénieur en Électrotechnique et Énergie`), sans tirets `--` ni esperluette `&`.
6. **Durée du stage PFE : toujours « 4 à 6 mois »** :
   - Sur chaque nouveau CV (et lettre de motivation sauf indication contraire), toujours indiquer **`4 à 6 mois`** (en français) ou **`4--6 month`** / **`4 to 6 months`** (en anglais) au lieu de `6 mois` / `6-month`.
