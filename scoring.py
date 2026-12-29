import pandas as pd

def filtrer_musique(df, reponses, min_musique):
    df_copie = df.copy()
    log = []

    for q_id, choix in reponses.items():
        if choix.get("ignorer"):
            log.append({"question" : q_id, "restantes" : len(df_copie) })
            continue

        col = choix.get("colonne")

        if "valeur" in choix:
            if choix["valeur"] is None:
                continue
            select = df_copie[col] == choix["valeur"]
        else:
            select = (df_copie[col] >= choix["min"]) & (df_copie[col]<= choix["max"])
        
        nouv_df = df_copie[select]

        if len(nouv_df) > min_musique:
            df_copie = nouv_df

    return df_copie, log


