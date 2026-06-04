# Template LaTeX

## Utilisation

1. Copie ce dossier sur le NAS, sous un nom de projet (par exemple `Z:\projets\mon_rapport\`)
2. Ouvre `projet.code-workspace` depuis VS Code (`Fichier → Ouvrir un espace de travail`)
3. À la première ouverture, VS Code te proposera d'installer les extensions recommandées — accepte
4. Édite `main.tex` ; à chaque `Ctrl+S`/`Cmd+S` la compilation est déclenchée via `latexmk`
5. Le PDF s'ouvre dans un onglet à côté

## Structure

- `main.tex` — document principal
- `references.bib` — bibliographie (format BibLaTeX)
- `build/` — sortie de compilation (créé automatiquement, exclu du sync)
- `projet.code-workspace` — config du workspace
- `.gitignore` — exclusions Git (si tu décides de versionner)

## Switch entre machines

Tout est cross-platform :
- Compilation : `latexmk` est identique sous Windows (TeX Live) et macOS (MacTeX)
- Encodage : UTF-8 partout
- Polices : Latin Modern, dispo dans toutes les distributions

Tu peux fermer sur une machine, ouvrir sur l'autre, rien ne change.

## Astuces

- **Aller au PDF depuis le source** : `Ctrl+Alt+J` (Win) / `Cmd+Option+J` (Mac) — SyncTeX
- **Aller au source depuis le PDF** : `Ctrl+Click` sur le PDF
- **Nettoyer les fichiers auxiliaires** : palette → "LaTeX Workshop: Clean up auxiliary files"
- **Changer le moteur de compilation** : palette → "LaTeX Workshop: Build with recipe" → choisis xelatex si tu utilises des polices système ou du texte multilingue non-latin
