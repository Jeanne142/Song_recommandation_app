# Application Streamlit : Recommandations musicales
Une application Streamlit qui permet, à partir d’un quiz de 11 questions, de recommander des morceaux de musique dans un jeu de données de 139 titres qui proviennent du site : https://saveonegame.com/music.

## Installation
```bash
# Création d’un environnement virtuel
python -m venv .venv
source .venv/bin/activate # sur Windows: .venv\Scripts\activate
# Installation des packages
pip install datasets
pip install pdoc
pip install streamlit
pip install pytest
pip install pandas
```

## Lancer l'application 
```bash
streamlit run application.py
```
L’interface interactive permettant de répondre au quiz.

## Tests
```bash
pytest -v
```
Tests permettant de vérifier que le classement des morceaux à partir de critères extraits des réponses est correct. Tests couvrant le cas d'une réponse vide, l'incrémentation du score pour les valeurs simples et les intervalles, la précision globale de la fonction, un DataFrame vide ainsi qu'une absence de fichier. 

## Génération de la documentation 
Faite automatiquement en utilisant pdoc. 

Création de la documentation dans un dossier “docs” :
```bash
pdoc scoring.py questions.py test_app.py -o docs
```

## Fichiers
- `application.py` : L’interface interactive Streamlit
- `creation_dataset.ipynb` : Le fichier permettant la création du jeu de données (non exécuté par l'application)
- `df_merged.csv` : Jeu de données final généré par creation_dataset.ipynb (139 morceaux)
- `questions.py` : Définition des questions et critères de réponse du quiz
- `scoring.py` :  Calculs des scores et classement des morceaux
- `test_app.py` : Tests faits avec pytest sur scoring.py
