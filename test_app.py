from scoring import filtrer_musique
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

