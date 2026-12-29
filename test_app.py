from scoring import filtrer_musique
from scoring import classer_musique
import pandas as pd

def test_filtre():
    df = pd.read_csv("df_merged.csv")
    reponses = {
        "explicit": {
            "colonne": "explicit",
            "réponse": "non",
            "valeur": False,
        }
    }
    df_copie, log = filtrer_musique(df, reponses, 3)
    assert len(df_copie) == 117

def test_valeur():
    df = pd.read_csv("df_merged.csv")
    reponses = {"q1": {"colonne": "tag", "valeur": "rock"}}
    df_copie, log = filtrer_musique(df, reponses, 3)
    assert(df_copie["tag"] == "rock").all()

def test_intervalle():
    df = pd.read_csv("df_merged.csv")
    reponses = {"q1": {"colonne": "energy", "min": 0.4, "max": 0.8}}
    df_copie, log = filtrer_musique(df, reponses, 3)
    assert all(0.4 <= e <= 0.8 for e in df_copie["energy"])

def test_none():
    df = pd.read_csv("df_merged.csv")
    df_copie, log = filtrer_musique(df, {}, 3)
    assert len(df_copie) == len(df)
    assert log == []

def test_scoring():
    df = pd.read_csv("df_merged.csv")
    ligne = df.loc[[39]]
    reponses = {
        "q0":  {"colonne": "year", "min": 1970, "max": 1979},
        "q1":  {"colonne": "tag", "valeur": "rock"},
        "q2":  {"colonne": "duration_ms", "min": 180_000, "max": 210_000},
        "q3":  {"colonne": "explicit", "valeur": False},
        "q4":  {"colonne": "danceability", "min": 0.65, "max": 1},
        "q5":  {"colonne": "energy", "min": 0.70, "max": 1},
        "q6":  {"colonne": "valence", "min": 0.65, "max": 1.0},
        "q7":  {"colonne": "acousticness", "min": 0.0, "max": 0.25},
        "q8":  {"colonne": "instrumentalness", "min": 0.0, "max": 0.15},
        "q9":  {"colonne": "speechiness", "min": 0.0, "max": 0.20},
        "q10": {"colonne": "tempo", "min": 125.0, "max": 300.0},
    }
    df_copie, log = classer_musique(ligne, reponses, 3)
    assert "score" in df_copie.columns
    assert df_copie["score"].iloc[0] == 6
