import pandas as pd
import streamlit as st

df = pd.read_csv("df_merged.csv")

st.markdown("""
<style>
[data-testid="stAppViewContainer"] {
        background-color: black;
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
    font-size: 0.85rem ;
}
</style>
""", unsafe_allow_html=True)

st.markdown("<p class='title'> Recommandation musicale</p>", unsafe_allow_html=True)
st.markdown("<p class='text'>Grâce à quelques questions je vais vous recommander une musique qui correspond à vos goûts parmis une sélection musicale diverse.</p>", unsafe_allow_html=True)
st.markdown("<p class='text'>Celle-ci provient du jeu en ligne save one song qui répertorie 56 ans de classiques.</p>", unsafe_allow_html=True)
st.image("Images/save_one.png")
st.markdown('<p class="légende">interface du site <a href="https://saveonegame.com/music" target="_blank">https://saveonegame.com/music</a></p>',unsafe_allow_html=True,)