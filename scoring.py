import pandas as pd

def classer_musique(df, reponses, min_score):
    """
    Fonction qui permet de calculer un score de correspondance et trie les 
    chansons du plus élevé au plus bas.

    Paramètres :
        df : Le DataFrame contenant les morceaux à évaluer.
        reponses : Dictionnaire des critères à appliquer aux morceaux.
        min_score : Le score minimal à inclure dans le résultat. 

    Renvoie : 
        df_copie : La copie du DataFrame à laquelle on a ajouté une colonne 
        "score" et triée par score décroissant.
        log_classe : Liste de dicts enregistrant les questions ignorées et le
    """
    df_copie = df.copy()
    log_classe = []
    df_copie["score"] = 0

    for q_id, choix in reponses.items():
        if choix.get("ignorer"):
            log_classe.append({"question" : q_id, "restantes" : len(df_copie) })
            continue

        col = choix.get("colonne")

        if "valeur" in choix:
            if choix["valeur"] is None:
                continue
            oui = df_copie[col] == choix["valeur"]
        elif "min" in choix and "max" in choix:
            oui = (df_copie[col] >= choix["min"]) & (df_copie[col] <= choix["max"])
        else:
            continue
        df_copie["score"] += oui.astype(int)
        log_classe.append({"question": q_id, "matches": int(oui.sum())})

        filtres_score = df_copie[df_copie["score"] >= min_score]
        if len(filtres_score) >= 10:
            df_copie = filtres_score

    return df_copie.sort_values("score", ascending=False), log_classe
