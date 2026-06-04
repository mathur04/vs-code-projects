# Guide d'installation VS Code multi-machines (Windows + macOS) avec NAS Synology

Ce guide t'accompagne pour configurer un environnement de travail cohérent entre ton PC Windows et ton MacBook Pro, avec tes projets centralisés sur le NAS Synology.

---

## 1. Principe d'architecture

Trois zones de stockage, chacune avec son rôle :

| Zone | Contenu | Raison |
|------|---------|--------|
| **NAS Synology** | Code source (`.tex`, `.py`, `.jl`), données, sorties PDF, fichiers `.bib`, images | Partagé entre les deux machines, sauvegardé |
| **Disque local de chaque machine** | VS Code, TeX Live/MacTeX, Python (via uv), Julia, environnements virtuels (`.venv`), dépôts Julia | Performance (le NAS est trop lent pour les milliers d'accès disque qu'un venv ou un compilateur génère) et compatibilité OS (un `.venv` Windows ne marche pas sur Mac) |
| **Cloud (Settings Sync de VS Code)** | Settings, extensions, raccourcis, snippets | Géré nativement par VS Code via un compte Microsoft ou GitHub, gratuit, propre |

**Règle à retenir** : *Tout ce qui est binaire compilé ou dépend de l'OS reste local. Tout ce qui est source reste sur le NAS. La config VS Code passe par Settings Sync.*

---

## 2. Monter le dossier partagé NAS

### Sur Windows

Le plus simple est de mapper le dossier comme lecteur réseau pour avoir un chemin stable.

1. Ouvre l'Explorateur de fichiers
2. Clic droit sur "Ce PC" → "Connecter un lecteur réseau"
3. Choisis une lettre (par exemple `Z:`)
4. Chemin : `\\<nom_ou_IP_du_NAS>\<nom_du_dossier_partagé>` (par exemple `\\synology\projets`)
5. Coche "Se reconnecter à la connexion" pour qu'il soit remonté à chaque démarrage
6. Authentifie-toi avec ton compte DSM

Tes projets seront alors accessibles à `Z:\` (ou la lettre choisie).

### Sur macOS

1. Dans le Finder : `Cmd + K` (ou Aller → Se connecter au serveur)
2. Adresse : `smb://<nom_ou_IP_du_NAS>/<nom_du_dossier_partagé>` (par exemple `smb://synology.local/projets`)
3. Authentifie-toi
4. Pour le monter automatiquement à chaque démarrage : Préférences Système → Utilisateurs et groupes → Ouverture → ajoute le dossier monté (apparaît dans le Finder)

Le dossier sera accessible à `/Volumes/projets/`.

**Astuce de portabilité** : crée un dossier `~/NAS` (ou similaire) sur chaque machine qui pointe vers le montage. Sur Mac, un lien symbolique `ln -s /Volumes/projets ~/NAS`. Sur Windows, tu peux utiliser une jonction `mklink /D %USERPROFILE%\NAS Z:\`. Ça permet de garder des chemins relatifs cohérents dans certains scripts.

---

## 3. Installer les distributions LaTeX

Recommandation : **TeX Live sur Windows, MacTeX sur macOS**. MacTeX, c'est TeX Live empaqueté pour Mac avec quelques outils en plus, donc on a la même base partout — mêmes packages, mêmes commandes (`pdflatex`, `xelatex`, `latexmk`, `biber`).

### Windows : TeX Live

1. Télécharge l'installeur depuis https://tug.org/texlive/windows.html
2. Choisis l'installation complète (~7 Go, mais évite les surprises de packages manquants)
3. Coche "Add to PATH" pendant l'installation

Vérification après installation, dans PowerShell :
```powershell
pdflatex --version
latexmk --version
```

### macOS : MacTeX

1. Télécharge depuis https://tug.org/mactex/
2. Installation graphique standard (~5 Go)

Vérification dans Terminal :
```bash
pdflatex --version
latexmk --version
```

`latexmk` est l'outil qu'on va utiliser pour la compilation depuis VS Code (il gère automatiquement les passes multiples nécessaires pour les TOC, références, bibliographie).

---

## 4. Installer Python avec uv

[uv](https://docs.astral.sh/uv/) est un gestionnaire Python moderne (écrit en Rust), 10 à 100× plus rapide que pip/poetry. Il gère à la fois les versions de Python et les environnements virtuels.

### Windows (PowerShell)

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### macOS (Terminal)

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Redémarre le terminal puis vérifie :
```bash
uv --version
```

Installe une version stable de Python (par exemple 3.12) :
```bash
uv python install 3.12
```

---

## 5. Configurer VS Code

### 5.1 Activer Settings Sync

Sur chaque machine, dans VS Code :

1. Clique sur l'icône engrenage en bas à gauche → "Backup and Sync Settings..."
2. Choisis "Sign in with GitHub" (ou Microsoft)
3. Coche au minimum : Settings, Keybindings, Extensions, Snippets

À partir de ce moment-là, quand tu installes une extension sur une machine, elle apparaît sur l'autre dans la minute qui suit. Idem pour tes settings.

### 5.2 Installer les settings.json

Copie le fichier `settings.json` fourni dans ce package vers ton emplacement utilisateur VS Code :

- **Windows** : `%APPDATA%\Code\User\settings.json`
- **macOS** : `~/Library/Application Support/Code/User/settings.json`

Tu n'as besoin de le faire que **sur une seule machine** : Settings Sync s'occupe de propager. Le fichier contient des blocs `[windows]` et `[macos]` pour gérer les différences (notamment les exclusions de file watcher).

### 5.3 Extensions à installer

Installe ces extensions via la palette (`Ctrl/Cmd + Shift + P` → "Install Extensions") sur **une seule machine** — Settings Sync les propagera :

**LaTeX**
- `James-Yu.latex-workshop` — compilation, preview PDF, autocomplétion, snippets
- `valentjn.vscode-ltex` (optionnel) — correcteur grammatical (FR/EN) pour les .tex

**Python**
- `ms-python.python` — base
- `ms-python.vscode-pylance` — autocomplétion avancée
- `charliermarsh.ruff` — linter + formatter ultra-rapide (recommandé avec uv)
- `ms-toolsai.jupyter` — notebooks

**Julia** (pour plus tard)
- `julialang.language-julia` — quand tu installeras Julia

**Confort**
- `streetsidesoftware.code-spell-checker` + `streetsidesoftware.code-spell-checker-french` — orthographe FR
- `eamodio.gitlens` (optionnel) — meilleure intégration Git
- `vscode-icons-team.vscode-icons` (optionnel) — icônes de fichiers plus lisibles

---

## 6. Installer Claude Code (agent IA)

Claude Code est l'agent IA en CLI développé par Anthropic. Tu lui décris une tâche en langage naturel, il lit ton projet, fait les modifications, lance les commandes nécessaires. Combiné à l'extension VS Code, tu vois les diffs en direct et tu peux les accepter ou refuser avant qu'ils soient appliqués.

### 6.1 Prérequis : Node.js

Claude Code nécessite Node.js (≥ 18) installé localement sur chaque machine.

**Windows** (via winget, livré avec Windows 10/11) :
```powershell
winget install OpenJS.NodeJS.LTS
```

**macOS** (via Homebrew, à installer d'abord depuis https://brew.sh si ce n'est pas fait) :
```bash
brew install node
```

Vérification (redémarre ton terminal d'abord) :
```bash
node --version    # v20+ idéalement
npm --version
```

### 6.2 Installation de Claude Code

Sur chaque machine :
```bash
npm install -g @anthropic-ai/claude-code
```

Vérification :
```bash
claude --version
```

### 6.3 Connexion à ton compte Claude

Tu as un abonnement Claude, donc pas besoin de clé API. Dans un terminal, lance :
```bash
claude
```

Au premier lancement, choisis l'option "Login with Claude" — une page d'authentification s'ouvre dans ton navigateur, tu te connectes avec ton compte Anthropic, et tu reviens dans le terminal. À faire une fois par machine (la session OAuth est stockée localement dans `~/.claude/`).

### 6.4 Extension VS Code

Dans VS Code, installe l'extension **Claude Code** (publisher : *Anthropic*). Une fois installée et VS Code redémarré :
- Une icône Claude apparaît dans la barre latérale
- Les modifications proposées par l'agent s'affichent en diff inline dans l'éditeur — tu acceptes ou tu refuses, hunk par hunk
- L'agent connaît automatiquement les fichiers que tu as ouverts (contexte plus pertinent)

L'extension détecte automatiquement le CLI Claude Code installé, pas de configuration supplémentaire.

### 6.5 Workflow type

Dans le terminal intégré VS Code (`` Ctrl+` `` ou `` Cmd+` ``) :
```bash
cd /chemin/vers/ton/projet     # ou directement si tu as ouvert le bon dossier
claude
```

Puis tu décris ce que tu veux en langage naturel. Quelques exemples adaptés à ton stack :

- *« Ajoute une section sur la distribution de Weibull dans le chapitre 2, avec les formules de densité, fonction de survie et taux de défaillance »* (LaTeX)
- *« Refactorise ce script pour utiliser numpy.vectorize au lieu de la boucle for, et ajoute un benchmark des deux versions »* (Python)
- *« Crée un test pytest qui vérifie que ma fonction de fiabilité R(t) est bien décroissante sur \[0, 1000] »*
- Plus tard en Julia : *« Convertis ce code Python en Julia en utilisant Distributions.jl »*

Claude proposera les changements ; tu valides (ou pas) avant qu'ils soient appliqués au disque.

### 6.6 Le fichier CLAUDE.md par projet

Chaque template (LaTeX et Python) inclut un fichier `CLAUDE.md` à la racine. C'est le fichier que Claude Code lit automatiquement à chaque session pour comprendre les conventions du projet — pense-le comme un README destiné à l'agent. Tu peux y noter les choses qui ne sont pas évidentes à la lecture du code : style préféré, outils utilisés, contraintes spécifiques.

Comme `CLAUDE.md` vit dans le dossier du projet (sur le NAS), il est disponible immédiatement sur l'autre machine — l'agent a les mêmes consignes des deux côtés.

### 6.7 Spécifique multi-machines

- **Login** : à refaire une fois par machine. La session OAuth est locale, pas synchronisée.
- **Config globale** (`~/.claude/`) : reste locale. Inutile de la mettre sur le NAS.
- **Config par projet** (`CLAUDE.md` à la racine, dossier `.claude/` optionnel pour des paramètres avancés) : sur le NAS avec ton code — l'agent retrouve ses repères dès que tu ouvres le projet sur l'autre machine.

### 6.8 Bon réflexe de sécurité

Claude Code te demande confirmation avant d'exécuter des commandes potentiellement destructrices (suppression de fichiers, modifications massives). Garde ce comportement par défaut au début. Tu peux passer en mode plus autonome plus tard une fois que tu sentiras bien l'outil, mais pour du code de recherche/thèse où la perte de quelques heures de travail fait mal, mieux vaut un click de plus.

---

## 7. Workflow type : créer un nouveau projet

### Pour un document LaTeX

1. Sur le NAS, crée un dossier `Z:\projets\ma_these\` (ou équivalent Mac)
2. Copie dedans le template `latex-template/` fourni dans ce package
3. Ouvre le `.code-workspace` qui s'y trouve depuis VS Code
4. Édite ton `main.tex` ; sauvegarde déclenche automatiquement la compilation (latexmk)
5. Le PDF s'affiche dans le panneau de droite

Quand tu passes à l'autre machine : tu rouvres simplement le même `.code-workspace`. Tout fonctionne immédiatement.

### Pour un projet Python

1. Sur le NAS, crée `Z:\projets\mon_analyse\`
2. Copie le template `python-template/` fourni
3. Sur la machine que tu utilises, ouvre un terminal dans le dossier et lance :
   ```bash
   uv sync
   ```
   Ça crée le `.venv` localement (par défaut dans le dossier, mais on l'a configuré pour aller dans un cache local — voir plus bas)
4. VS Code détecte automatiquement l'environnement (sinon : `Ctrl/Cmd + Shift + P` → "Python: Select Interpreter")
5. Quand tu passes à l'autre machine : `uv sync` à nouveau, ça prend quelques secondes

**Important sur les `.venv`** : ils sont exclus du sync NAS via le `.gitignore` du template. Ils sont reconstruits localement à chaque machine. C'est la bonne pratique : un venv contient des binaires spécifiques à l'OS, donc on ne le partage jamais.

---

## 8. Préparer Julia (quand tu y arriveras)

Quand tu seras prêt à coder en Julia :

### Installation (juliaup, l'équivalent de uv pour Julia)

Windows :
```powershell
winget install --id=Julialang.Juliaup -e
```

macOS :
```bash
curl -fsSL https://install.julialang.org | sh
```

### Configuration pour le multi-machines

Crée une variable d'environnement `JULIA_DEPOT_PATH` qui pointe vers un dossier **local** sur chaque machine (pas le NAS). Par défaut Julia met son dépôt dans `~/.julia` ce qui est déjà local et parfait — donc rien à faire.

Pour tes projets, chaque dossier de projet contient un `Project.toml` (les dépendances) et un `Manifest.toml` (les versions exactes). Ces deux fichiers vivent sur le NAS avec ton code. Quand tu arrives sur une machine :

```julia
] activate .
] instantiate
```

Ça installe les packages localement à partir du `Manifest.toml`. Pile le même pattern que `uv sync`.

### Packages utiles pour ton domaine (fiabilité / optimisation maintenance)

À installer dans tes projets le moment venu : `Distributions.jl`, `StatsBase.jl`, `DataFrames.jl`, `Turing.jl` (probabiliste), `JuMP.jl` (optimisation), `Plots.jl` ou `Makie.jl`. Pour la fiabilité spécifiquement, `Reliability.jl` existe mais l'écosystème est moins fourni qu'en R — souvent on combine les briques génériques.

---

## 9. Récapitulatif des choses à NE PAS faire

- Ne mets pas de `.venv`, `node_modules`, ou `.julia` sur le NAS — performance désastreuse et incompatibilité OS
- Ne mets pas VS Code lui-même sur le NAS — chaque machine doit avoir sa propre installation locale
- N'utilise pas Git via le NAS pour de gros dépôts collaboratifs — pour tes projets perso c'est OK, mais si tu commences à collaborer, héberge sur GitHub/GitLab à la place et ne garde sur le NAS que des projets perso
- Ne synchronise pas les fichiers de cache LaTeX (`.aux`, `.log`, `.fls`, `.fdb_latexmk`, `.synctex.gz`) — le `.gitignore` du template les exclut déjà, mais si tu utilises Synology Drive avec des règles de sync, ajoute-les aux exclusions

---

## 10. Si tu rencontres une lenteur

VS Code peut devenir lent si son file watcher scanne le NAS entier. Le `settings.json` fourni inclut des exclusions sensées. Si tu sens quand même une lenteur :

- Ajoute le dossier qui pose problème à `files.watcherExclude` dans `settings.json`
- Évite d'ouvrir un dossier racine énorme (genre tout `Z:\projets`) — ouvre plutôt un projet précis
- Sur Windows, vérifie que le NAS est monté en SMB3 (pas SMB1, qui est lent et obsolète)

---

## 11. Et après ?

Quand tu auras quelques projets en route, viens me voir avec des questions plus précises :
- Mise en place d'un template LaTeX pour ta thèse ou tes rapports
- Configuration d'un workflow Jupyter pour tes analyses stat
- Mise en route d'un projet Julia avec Turing.jl ou JuMP.jl
- Ajout de Git pour versionner tes projets (très recommandé même seul)
- Affinement de tes fichiers `CLAUDE.md` pour que l'agent comprenne mieux ton style
