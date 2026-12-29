import pandas as pd
import streamlit as st
from scoring import filtrer_musique
from scoring import classer_musique
from questions import questions

df = pd.read_csv("df_merged.csv")

st.set_page_config(page_title="Song recomandation", page_icon="🎵")

st.markdown("""
<style>
[data-testid="stAppViewContainer"] {
        background-color: black;
}
div[data-testid="stRadio"] label p {
    color: #ffffff !important;
    }
.stMarkdown p.title, .title {
    text-align: center;
    color: #ffc21b ;
    font-size: 2rem ;
    font-family: 'Playfair Display', Georgia, 'Times New Roman', serif;
    font-weight: bold !important;
    margin-bottom: 0.5em;
}
.stMarkdown p.text, .text {
    color: white ;
}
.stMarkdown p.légende, .légende {
    color: white ;
    font-size: 0.82rem ;
}
</style>
""", unsafe_allow_html=True)

st.markdown("<p class='title'> Recommandation musicale</p>", unsafe_allow_html=True)
st.markdown("<p class='text'>Grâce à quelques questions je vais vous recommander une musique qui correspond à vos goûts parmis une sélection musicale diverse.</p>", unsafe_allow_html=True)
st.markdown("<p class='text'>Celle-ci provient du jeu en ligne save one song qui répertorie 56 ans de classiques.</p>", unsafe_allow_html=True)
st.image("Images/save_one.png")
st.markdown('<p class="légende">interface du site <a href="https://saveonegame.com/music" target="_blank">https://saveonegame.com/music</a></p>',unsafe_allow_html=True,)

reponses = {}
for i, q in enumerate(questions):
    q_id = f"q{i}"
    rep = [r["réponse"] for r in q["réponses"]]
    choix = st.radio(q["question"], rep, key=q_id)

    entree = next(r for r in q["réponses"] if r["réponse"] == choix)

    reponse = {"colonne" : q["colonne"]}
    if "valeur" in entree:
        reponse["valeur"] = entree["valeur"]
    else:
        reponse["min"] = entree["min"]
        reponse["max"] = entree["max"]
    
    reponses[q_id] = reponse

resultat, log = filtrer_musique(df, reponses, 5)
resultat, log = classer_musique(resultat, reponses, 3)

st.write(f"<p class='text'>Voici les chansons correspondent le mieux à tes goûts</p>", unsafe_allow_html=True)
st.dataframe(resultat.head(10)[["title", "artist", "year", "score"]])