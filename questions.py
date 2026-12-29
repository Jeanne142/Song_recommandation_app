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
        "question" : "Quelle durée approximative de morceau te plait le plus ? :",
        "réponses": [
                {"réponse": "2m 30s", "min": 0, "max": 180_000},          
                {"réponse": "3m", "min": 180_000, "max": 210_000},        
                {"réponse": "3m 30s", "min": 210_000, "max": 240_000},     
                {"réponse": "4m", "min": 240_000, "max": 270_000},       
                {"réponse": "4m 30s", "min": 270_000, "max": 300_000},    
                {"réponse": "5m", "min": 300_000, "max": 330_000},        
                {"réponse": "5m 30s", "min": 330_000, "max": 360_000},    
                {"réponse": "6m ou plus", "min": 360_000, "max": 1_000_000}, 
    ],
    },
    {
        "colonne" : "explicit",
        "question" : "Es-tu choqué par un langage vulgaire ? :",
        "réponses" : [
            {"réponse" : "oui", "valeur": False},
            {"réponse" : "non", "valeur": True},
        ]
    },
    {
        "colonne" : "danceability",
        "question" : "Cherches tu une musique sur laquelle danser ? :",
        "réponses" : [
            {"réponse" : "oui", "min":0.65, "max":1},
            {"réponse" : "non", "min":0, "max":0.45},
            {"réponse" : "pas particulièrement", "min":0.45, "max":0.65},
        ]
    },
    {
        "colonne" : "energy",
        "question" : "Cherches tu une musique énergique ? :",
        "réponses" : [
            {"réponse" : "oui", "min":0.70, "max":1},
            {"réponse" : "non", "min":0, "max":0.45},
            {"réponse" : "pas particulièrement", "min":0.40, "max":0.70},
        ]
    },
    {
        "colonne" : "valence",
        "question" : "Cherches tu une musique avec une ambiance joyeuse ? :",
        "réponses" : [
            {"réponse" : "oui", "min": 0.65, "max": 1.0},
            {"réponse" : "non", "min": 0.0, "max": 0.35},
            {"réponse" : "pas particulièrement", "min": 0.35, "max": 0.65},
        ]
    },
    {
        "colonne" : "acousticness",
        "question": "Plutôt acoustique ou production électronique ?",
        "réponses": [
            {"réponse": "Surtout électronique", "min": 0.0, "max": 0.25},
            {"réponse": "Mixte", "min": 0.25, "max": 0.60},
            {"réponse": "Très acoustique", "min": 0.60, "max": 1.0},
        ],
    },
    {
        "colonne" : "instrumentalness",
        "question" : "Tu préfères une musique avec beaucoup de chant ou plus d'instrumental ? :",
        "réponses" : [
            {"réponse" : "plus de chant", "min": 0.0, "max": 0.15},
            {"réponse" : "plus d'instrumental", "min": 0.50, "max": 1.0},
            {"réponse" : "Un mélange des deux", "min": 0.15, "max": 0.50},
        ]
    },
    {
        "colonne" : "speechiness", 
        "question" : "Tu préfères les musiques chantées ou parlées ? :",
        "réponses" : [
            {"réponse" : "chantées", "min": 0.0, "max": 0.20},
            {"réponse" : "parlées", "min": 0.20, "max": 0.40},
            {"réponse" : "Un mélange des deux", "min": 0.40, "max": 1.0},
        ]
    },
    {
        "colonne" : "tempo",
        "question" : "Quel rythme préfères-tu ? :",
        "réponses" : [
            {"réponse" : "rapide", "min": 125.0, "max": 300.0},
            {"réponse" : "lent", "min": 0.0, "max": 90.0},
            {"réponse" : "moyen", "min": 90.0, "max": 125.0},
        ]
    },
]
    
