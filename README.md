# Projet PDF

Ce programme extrait le texte d'un fichier PDF, l'enregistre dans un fichier texte,
puis compte le nombre d'occurrences de chaque caractère.

## Fichier à traiter

Le fichier PDF suivant est déjà fourni à la racine du dépôt. Après le `git clone`, il est donc présent dans le dossier du projet :

```text
Histoire_yole_Man_Ninon.pdf
```

La commande Docker lit ce PDF et crée `Histoire_yole_Man_Ninon.txt` à la racine du projet. Il n'est pas nécessaire que le fichier `.txt` existe avant le premier lancement : il est créé automatiquement, puis remplacé à chaque nouvelle exécution.

## Récupérer le projet avec Git

Prérequis : Git installé. Dans PowerShell, clonez le dépôt puis entrez dans son dossier :

```powershell
git clone https://github.com/MRV972/Projet_Huffman_Sockets_2026.git
cd Projet_Huffman_Sockets_2026
```

## Lancer avec Docker

Prérequis : Docker Desktop avec Docker Compose.

Depuis le dossier du projet, exécutez :

```powershell
docker compose run --build --rm conversion
```

Le dossier du projet est monté dans le conteneur. Le fichier texte créé est donc disponible
dans le dossier du projet après l'exécution.

### Affichage dans le terminal

Le programme affiche d'abord `Conversion terminée !`, puis le nombre d'occurrences de chaque caractère du texte extrait, sous la forme `caractère : nombre`. Les lettres sont comptées en minuscules ; les espaces et les signes de ponctuation sont aussi comptés. Certains caractères, comme les espaces ou les retours à la ligne, peuvent être difficiles à distinguer dans l'affichage.

Exemple de sortie (les nombres ci-dessous sont fictifs et l'affichage réel contient davantage de caractères) :

```text
Conversion terminée !
h : 14
i : 9
s : 7
```

## Fichiers principaux

- `main.py` : lance la conversion et affiche les comptes.
- `function.py` : contient les fonctions d'extraction et de comptage.
- `requirements.txt` : liste les dépendances Python.
- `Dockerfile` et `compose.yaml` : configurent l'exécution avec Docker.
