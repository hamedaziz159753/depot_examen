abcdefghi
# Equipment Manager

Application web pédagogique de gestion d'un parc informatique, développée avec Flask et SQLAlchemy.

## Fonctionnalités

- Afficher les équipements et quelques statistiques.
- Ajouter, modifier et supprimer un équipement.
- Rechercher par nom, catégorie, numéro de série ou emplacement.
- Vérifier l'état de santé de l'application via `/health`.
- Utiliser SQLite en lancement local ou PostgreSQL via `DATABASE_URL`.

## Prérequis

- Python 3.10 ou supérieur
- pip

## Lancement local (SQLite)

### Windows PowerShell

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python run.py
```

### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python run.py
```

Ouvrir http://localhost:5000 dans le navigateur.

La base SQLite `it_equipment.db` est créée automatiquement.

## Utilisation de PostgreSQL

Définir la variable `DATABASE_URL` avant de lancer l'application.

Exemple :

```text
postgresql+psycopg://taskuser:taskpass@localhost:5432/equipmentdb
```

PowerShell :

```powershell
$env:DATABASE_URL = "postgresql+psycopg://taskuser:taskpass@localhost:5432/equipmentdb"
python run.py
```

Linux / macOS :

```bash
export DATABASE_URL="postgresql+psycopg://taskuser:taskpass@localhost:5432/equipmentdb"
python run.py
```

Pour un déploiement Docker Compose, l'hôte dans l'URL devra correspondre au nom du service PostgreSQL défini dans le fichier Compose.

## Exécution des tests

```bash
pytest -v
```

Les tests utilisent une base SQLite temporaire indépendante. Ils ne nécessitent pas de serveur PostgreSQL.

## Routes principales

| Méthode | Route | Rôle |
|---|---|---|
| GET | `/` | Liste et recherche |
| GET, POST | `/equipment/add` | Ajouter |
| GET, POST | `/equipment/<id>/edit` | Modifier |
| POST | `/equipment/<id>/delete` | Supprimer |
| GET | `/health` | Vérification de disponibilité |

## Consignes pour l'examen DevOps

Les étudiants reçoivent le code de l'application et doivent réaliser eux-mêmes :

- `Dockerfile`
- `compose.yaml`
- `Jenkinsfile`

Ils doivent également versionner le projet avec Git et configurer le pipeline Jenkins selon le sujet d'examen.

changement du branche