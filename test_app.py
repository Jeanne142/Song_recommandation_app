from scoring import filtrer_musique
import pandas as pd


def test_min():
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
