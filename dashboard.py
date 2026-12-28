import streamlit as st

st.set_page_config(page_title="Play Store Dashboard", layout="wide")
st.title("Play Store Performance Dashboard")

URL = "https://public.tableau.com/views/Project4_1_17984429560650/1_APPCategory"
st.iframe(f"{URL}?:embed=true&:showVizHome=no&:tabs=yes", height=850)
