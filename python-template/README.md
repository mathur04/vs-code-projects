# Template projet Python (uv)

## Première utilisation sur une nouvelle machine

Depuis le dossier du projet, dans un terminal :

```bash
uv sync
```

Cette commande lit `pyproject.toml` et `uv.lock` (créé après le premier `uv sync`),
puis construit le `.venv` localement avec exactement les bonnes versions. Quelques secondes.

Pour ajouter une dépendance :

```bash
uv add scikit-learn
uv add --dev mypy        # dépendance de dev
```

Pour exécuter un script :

```bash
uv run python src/main.py
```

Ou plus simplement, une fois le venv créé, VS Code détecte l'interpréteur et tu peux lancer
avec `F5` ou `Run`.

## Structure proposée

```
.
├── pyproject.toml          # dépendances + config ruff
├── uv.lock                 # verrouillage des versions (créé par `uv sync`)
├── projet.code-workspace   # config workspace VS Code
├── README.md
├── .gitignore
├── src/                    # ton code
│   └── main.py
├── tests/                  # tests pytest (à créer si besoin)
├── notebooks/              # notebooks Jupyter (à créer si besoin)
└── data/                   # données (raw/ et temp/ exclues du sync)
```

## Switch entre machines

1. Travaille, sauvegarde — le code part sur le NAS automatiquement
2. Passe sur l'autre machine, ouvre le workspace
3. Lance `uv sync` (rapide grâce au cache global de uv)
4. Reprends où tu en étais

Le `.venv` n'est jamais synchronisé : il est reconstruit localement à chaque fois.
C'est volontaire — les binaires ne sont pas compatibles entre Windows et macOS.

## Notebooks Jupyter dans VS Code

Crée un fichier `.ipynb` directement dans VS Code. Quand tu lances la première cellule,
il te demandera quel kernel utiliser : choisis l'interpréteur du `.venv` du projet
(VS Code le détecte automatiquement si tu as bien fait `uv sync` au préalable).
