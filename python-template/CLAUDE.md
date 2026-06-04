# Contexte projet pour Claude Code

Projet Python, analyse de données / calcul scientifique. Domaine : fiabilité et optimisation de maintenance (probabilité, statistique).

## Environnement

- Python ≥ 3.12
- Gestionnaire : **uv** (pas pip, pas conda, pas poetry)
- Manifest : `pyproject.toml` + `uv.lock`
- Venv : `.venv/` local (jamais committé, jamais sur le NAS)

## Commandes uv à utiliser

- Ajouter une dépendance : `uv add <package>` (et `uv add --dev <package>` pour le dev)
- Retirer : `uv remove <package>`
- Synchroniser : `uv sync` (reconstruit le venv depuis le lock)
- Lancer un script : `uv run python src/<file>.py`
- Lancer pytest : `uv run pytest`

**Ne pas utiliser** `pip install` directement — ça casserait la synchro entre `pyproject.toml` et le venv.

## Style

- Formatage : **ruff** (configuré dans `pyproject.toml`, ligne max 100)
- Lint : ruff aussi (règles E, W, F, I, N, UP, B, SIM)
- Type hints encouragés sur les fonctions publiques
- Docstrings au format Google ou NumPy (homogène dans un même projet)

## Structure

```
src/         # code
tests/       # tests pytest (à créer)
notebooks/   # notebooks Jupyter (à créer)
data/raw/    # données brutes (exclues du sync NAS)
data/temp/   # cache temporaire (exclu)
```

## Bibliothèques privilégiées (pour le domaine)

- Calcul : `numpy`, `scipy.stats`, `scipy.optimize`
- Données : `pandas`
- Visualisation : `matplotlib`, éventuellement `seaborn`
- Inférence bayésienne : `pymc` (équivalent Python de Turing.jl)
- Survie / fiabilité : `lifelines` (modèles de survie), `reliability` (loi Weibull, courbes de fiabilité)

## Pour Claude Code

- Avant d'ajouter une dépendance lourde (genre `tensorflow`, `torch`), demander confirmation — `scipy.stats` suffit pour la plupart des modèles de fiabilité.
- Préférer la vectorisation NumPy aux boucles `for` quand c'est lisible.
- Pour les fonctions de probabilité/statistique : toujours mentionner les hypothèses du modèle (i.i.d., loi supposée, paramètres) en docstring.
- Si tu écris un script de simulation, fixer une `seed` reproductible (`np.random.default_rng(seed=42)`).
- Ne jamais committer dans `data/raw/` — ces données peuvent être volumineuses ou sensibles.
