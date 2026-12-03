# Projet PDF

Ce programme extrait le texte d'un fichier PDF, l'enregistre dans un fichier texte,
puis compte le nombre d'occurrences de chaque caractère.

## Fichier à traiter

Le programme attend le fichier suivant à la racine du projet :

```text
Histoire_yole_Man_Ninon.pdf
```

Le fichier `Histoire_yole_Man_Ninon.txt` est créé ou remplacé à chaque exécution.

## Lancer avec Docker

Prérequis : Docker Desktop avec Docker Compose.

Depuis le dossier du projet, exécutez :

```powershell
docker compose run --build --rm conversion
```

Le dossier du projet est monté dans le conteneur. Le fichier texte créé est donc disponible
dans le dossier du projet après l'exécution.

## Fichiers principaux

- `main.py` : lance la conversion et affiche les comptes.
- `function.py` : contient les fonctions d'extraction et de comptage.
- `requirements.txt` : liste les dépendances Python.
- `Dockerfile` et `compose.yaml` : configurent l'exécution avec Docker.
