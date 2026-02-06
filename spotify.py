import streamlit as st
import pandas as pd

st.set_page_config(
    layout="wide",
    page_title="Spotify Songs",
)

df = pd.read_csv("spotify_data.csv")

df.set_index("Track", inplace=True)

st.bar_chart(df[df["Stream"] > 1000000000] ["Stream"])


