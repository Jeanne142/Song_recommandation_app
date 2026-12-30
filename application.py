"""Application Streamlit de recommandation musicale."""

import pandas as pd
import streamlit as st
from scoring import classer_musique
from questions import questions

df = pd.read_csv("df_merged.csv")

st.set_page_config(page_title="Recommandation musicale", page_icon="🎵")

st.markdown("""
<style>
[data-testid="stAppViewContainer"] {
        background-color: black;
}
div[data-testid="stRadio"] label p {
    color: #ffffff !important;
    font-size: 1rem !important;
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
.text, .couleur {
    display: inline;
    color: #ffc21b;
}
.text_titre {
    display: inline;
    color: white;
    font-size: 1.5rem !important;
}
</style>
""", unsafe_allow_html=True)

if "demarre" not in st.session_state:
    st.session_state["demarre"] = False
    st.session_state["step"] = 0
    st.session_state["reponses"] = {}
    st.session_state["choix"] = []

if not st.session_state["demarre"]:
    st.markdown("<p class='title'> Recommandation musicale</p>", unsafe_allow_html=True)
    st.markdown("<p class='text'>Grâce à quelques questions, je vais vous recommander des morceaux qui correspondent à vos goûts parmi une sélection de titres variée.</p>", unsafe_allow_html=True)
    st.markdown("<p class='text'>Celle-ci provient du jeu en ligne Save One Game qui, dans sa catégorie \"music\", répertorie 56 ans de classiques.</p>", unsafe_allow_html=True)
    st.image("Images/save_one.png")
    st.markdown('<p class="légende">interface du site <a href="https://saveonegame.com/music" target="_blank">https://saveonegame.com/music</a></p>',unsafe_allow_html=True,)

    if st.button("Commencer le quiz"):
        st.session_state["demarre"] = True
        st.rerun()

else:
    step = st.session_state["step"]

    if step < len(questions):
        st.write(f"<p class='text_titre'><strong>Le quiz</strong></p>", unsafe_allow_html=True)
        q = questions[step]
        progress = step / len(questions)
        st.progress(progress)
        rep = [r["réponse"] for r in q["réponses"]]
        choix = st.radio(q["question"], rep, key=f"q{step}")

        if st.button("Suivant", disabled=choix is None):
            entree = next(r for r in q["réponses"] if r["réponse"] == choix)
            reponse = {"colonne" : q["colonne"]}
            if "valeur" in entree:
                reponse["valeur"] = entree["valeur"]
            else:
                reponse["min"] = entree["min"]
                reponse["max"] = entree["max"]

            st.session_state["reponses"][f"q{step}"] = reponse
            st.session_state["choix"].append(choix)
            st.session_state["step"] += 1
            st.rerun()
    else:
        resultat, log = classer_musique(df, st.session_state["reponses"], 3)
        st.write(f"<p class='text_titre'><strong>Résumé de tes choix</strong></p>", unsafe_allow_html=True)

        for q, c in zip(questions, st.session_state["choix"]):
            st.markdown(
                f"<p class='text'>{q['question']}</p><p class='couleur'> <strong>{c}</strong></p>",
                unsafe_allow_html=True,
            )
        st.write("")
        st.write(f"<p class='text_titre'><strong>Les morceaux qui correspondent le plus à tes goûts</strong></p>", unsafe_allow_html=True)
        st.dataframe(resultat.head(10)[["title", "artist", "year", "score"]], hide_index=True)
        if st.button("Recommencer"):
            st.session_state.clear()
            st.rerun()