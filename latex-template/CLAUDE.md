# Contexte projet pour Claude Code

Document LaTeX, rédaction académique en français.

## Compilation

- Moteur : `latexmk -pdf` (recette par défaut dans `projet.code-workspace`)
- Alternative XeLaTeX si polices système : `latexmk -xelatex`
- Bibliographie : `latexmk -bibtex` (utilise biber côté backend BibLaTeX)
- Sortie dans `build/` (créé automatiquement)

Ne pas éditer les fichiers dans `build/` — ils sont régénérés à chaque compilation.

## Style

- Français : `\usepackage[french]{babel}`
- Encodage : UTF-8 (`\usepackage[utf8]{inputenc}`)
- Police : Latin Modern (`\usepackage{lmodern}`)
- Format de page : A4, marges 2.5 cm
- Espacement : `parskip` (pas d'indentation, espace entre paragraphes)
- Liens : `hyperref` avec `colorlinks=true`, couleur bleu sombre

## Bibliographie

- BibLaTeX + Biber (PAS BibTeX classique)
- Fichier : `references.bib`
- Style : numérique, tri par ordre d'apparition (`sorting=none`)
- Citation : `\cite{clé}`, affichage : `\printbibliography`

## Maths

Packages disponibles : `amsmath`, `amssymb`, `amsthm`, `mathtools`.
Préférer `\eqref{label}` à `\ref{label}` pour les équations.

## Conventions de rédaction

- Notation probabiliste standard : majuscules pour variables aléatoires (X, Y), minuscules pour réalisations
- Espérance `\mathbb{E}[\cdot]`, probabilité `\mathbb{P}(\cdot)`
- Domaine : fiabilité et optimisation de maintenance — vocabulaire spécifique (taux de défaillance λ(t), fonction de survie/fiabilité R(t), MTBF, etc.)

## Pour Claude Code

- Avant d'ajouter un package LaTeX exotique, vérifier qu'il est disponible dans TeX Live (la distribution utilisée). Si doute, mentionner l'incertitude.
- Pour des formules longues, utiliser `align` ou `equation` plutôt que `eqnarray` (obsolète).
- Toujours fournir des labels (`\label{}`) sur les équations, figures et tableaux importants.
- Si suggestion de structure de document (sections, chapitres), demander confirmation avant d'éclater `main.tex` en plusieurs fichiers.
