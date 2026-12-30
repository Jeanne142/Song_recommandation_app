from scoring import classer_musique
import pandas as pd

def test_filtre():
    """Vérifie que le score augmente pour les chanson est classées non explicite."""
    df = pd.read_csv("df_merged.csv")
    reponses = {
        "explicit": {
            "colonne": "explicit",
            "réponse": "non",
            "valeur": False,
        }
    }
    df_copie, log = classer_musique(df, reponses, 3)
    assert "score" in df_copie.columns
    non_explicit = df_copie["explicit"] == False
    assert (df_copie.loc[non_explicit, "score"]>= 1).sum() == 117

def test_intervalle():
    """Vérifie que le score augmente pour les chansons dont l'énergie est entre 0.4 et 0.8."""
    df = pd.read_csv("df_merged.csv")
    reponses = {"q1": {"colonne": "energy", "min": 0.4, "max": 0.8}}
    df_copie, log = classer_musique(df, reponses, 3)
    energy = (df_copie["energy"] >= reponses["q1"]["min"]) & (df_copie["energy"] <= reponses["q1"]["max"])
    assert (df_copie.loc[energy, "score"]>= 1).sum() == 79

def test_none():
    """Vérifie que toutes les lignes sont conservées et que le log est vide quand il n'y a pas de réponse."""
    df = pd.read_csv("df_merged.csv")
    df_copie, log = classer_musique(df, {}, 3)
    assert len(df_copie) == len(df)
    assert log == []

def test_scoring():
    """Vérifie que le score de la chanson à l'index 39 vaut bien 6 sur 11 critères."""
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

def test_df_vide_et_colonne_score_existante():
    """Vérifie que la fonction ne plante pas sur un DataFrame vide avec colonne score existante. Il vérifie également que le log est formé correctement."""
    df = pd.DataFrame({"energy": pd.Series([], dtype="float64"), "score": pd.Series([], dtype="int64")})
    df_copie, log = classer_musique(df, {"q1": {"colonne": "energy", "min": 0.2, "max": 0.8}}, min_score=1)
    assert len(df_copie) == 0
    assert log == [{"question": "q1", "matches": 0}]

def test_fichier_manquant():
    """Vérifie que l'absence de fichier est considérée sans faire échouer le test."""
    df = "introuvable.csv"
    try:
        pd.read_csv(df)
    except FileNotFoundError:
        assert True
    else:
        pytest.fail("FileNotFoundError n'a pas été levée")
