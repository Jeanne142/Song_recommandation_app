from typing import Dict, List, Any

"""Configuration des questions posées pour filtrer les chansons du df."""

questions: List[Dict[str, Any]]  = [
    {
        "colonne" : "year",
        "question" : "Quelle période musicale préfères-tu ? :",
        "réponses": [
                {"réponse": "1970s", "min": 1970, "max": 1979},
                {"réponse": "1980s", "min": 1980, "max": 1989},
                {"réponse": "1990s", "min": 1990, "max": 1999},
                {"réponse": "2000s", "min": 2000, "max": 2009},
                {"réponse": "2010s", "min": 2010, "max": 2019},
                {"réponse": "2020s", "min": 2020, "max": 2029},
            ],
    },
    {
        "colonne" : "tag",
        "question" : "Quel genre musical écoutes-tu ? :",
        "réponses" : [
            {"réponse" : "Rock", "valeur": "rock"},
            {"réponse" : "Country", "valeur": "country"},
            {"réponse" : "R’n’B", "valeur": "rb"},
            {"réponse" : "Pop", "valeur": "pop"},
            {"réponse" : "Rap", "valeur": "rap"},
        ]
    },
    {
        "colonne" : "duration_ms",
        "question" : "Quelle est la durée idéale d'un morceau pour toi ? :",
        "réponses": [
                {"réponse": "Moins de 3 min", "min": 0, "max": 180_000},
                {"réponse": "3 à 4 min", "min": 180_000, "max": 240_000},
                {"réponse": "4 à 5 min", "min": 240_000, "max": 300_000},
                {"réponse": "5 à 6 min", "min": 300_000, "max": 3_600_000},    
                {"réponse": "6m ou plus", "min": 360_000, "max": 1_000_000}, 
    ]
    },
    {
        "colonne" : "explicit",
        "question" : "Préfères-tu éviter les paroles vulgaires ? :",
        "réponses" : [
            {"réponse" : "Oui", "valeur": False},
            {"réponse" : "Non", "valeur": True},
        ]
    },
    {
        "colonne" : "danceability",
        "question" : "Cherches-tu une musique sur laquelle danser ? :",
        "réponses" : [
            {"réponse" : "Oui", "min":0.65, "max":1},
            {"réponse" : "Non", "min":0, "max":0.45},
            {"réponse" : "Moyennement", "min":0.45, "max":0.65},
        ]
    },
    {
        "colonne" : "energy",
        "question" : "Cherches-tu une musique énergique ? :",
        "réponses" : [
            {"réponse" : "Oui", "min":0.70, "max":1},
            {"réponse" : "Non", "min":0, "max":0.45},
            {"réponse" : "Moyennement", "min":0.45, "max":0.70},
        ]
    },
    {
        "colonne" : "valence",
        "question" : "Cherches-tu une musique avec une ambiance joyeuse ? :",
        "réponses" : [
            {"réponse" : "Oui", "min": 0.65, "max": 1.0},
            {"réponse" : "Non", "min": 0.0, "max": 0.35},
            {"réponse" : "Moyennement", "min": 0.35, "max": 0.65},
        ]
    },
    {
        "colonne" : "acousticness",
        "question": "Préfères-tu une musique plutôt acoustique ou plutôt électronique ?",
        "réponses": [
            {"réponse": "Plutôt électronique", "min": 0.0, "max": 0.25},
            {"réponse": "Plutôt acoustique", "min": 0.60, "max": 1.0},
            {"réponse": "Mixte", "min": 0.25, "max": 0.60},
        ],
    },
    {
        "colonne" : "instrumentalness",
        "question" : "Préfères-tu une musique avec beaucoup de chant ou plus d'instrumental ? :",
        "réponses" : [
            {"réponse" : "Beaucoup de chant", "min": 0.0, "max": 0.15},
            {"réponse" : "Plus d'instrumental", "min": 0.50, "max": 1.0},
            {"réponse" : "Un mélange des deux", "min": 0.15, "max": 0.50},
        ]
    },
    {
        "colonne" : "speechiness", 
        "question" : "Préfères-tu les musiques chantées ou parlées ? :",
        "réponses" : [
            {"réponse" : "Chantées", "min": 0.0, "max": 0.20},
            {"réponse" : "Plutôt parlées", "min": 0.40, "max": 1},
            {"réponse" : "Un mélange des deux", "min": 0.20, "max": 0.40},
        ]
    },
    {
        "colonne" : "tempo",
        "question" : "Quel rythme musical préfères-tu ? :",
        "réponses" : [
            {"réponse" : "Rapide", "min": 125.0, "max": 300.0},
            {"réponse" : "Lent", "min": 0.0, "max": 90.0},
            {"réponse" : "Moyen", "min": 90.0, "max": 125.0},
        ]
    },
]
    
