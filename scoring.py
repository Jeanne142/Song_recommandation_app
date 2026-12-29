import pandas as pd

def classer_musique(df, reponses, min_score):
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
