import streamlit as st

st.set_page_config(page_title="Play Store Dashboard", layout="wide")
st.title("Play Store Performance Dashboard")

URL = "paste-your-tableau-public-link"   # without anything after "?"
st.iframe(f"{URL}?:embed=true&:showVizHome=no", height=850)
