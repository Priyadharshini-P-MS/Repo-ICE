import streamlit as st
import pandas as pd

st.set_page_config(page_title="Witness Archive Dashboard", layout="wide")

@st.cache_data
def load_data():
    return pd.read_csv("ICE_Chicago_REAL_dataset.csv")

df = load_data()

st.title("Witness Archive: ICE Enforcement Narratives in Chicago")

emotion_filter = st.sidebar.multiselect("Filter by Emotion", sorted(df["Emotion"].unique()))
theme_filter = st.sidebar.multiselect("Filter by Theme", sorted(df["Theme"].unique()))
source_filter = st.sidebar.multiselect("Filter by Source", sorted(df["Source"].unique()))

filtered_df = df.copy()
if emotion_filter:
    filtered_df = filtered_df[filtered_df["Emotion"].isin(emotion_filter)]
if theme_filter:
    filtered_df = filtered_df[filtered_df["Theme"].isin(theme_filter)]
if source_filter:
    filtered_df = filtered_df[filtered_df["Source"].isin(source_filter)]

st.markdown(f"**Total Matching Narratives:** {len(filtered_df)}")

for _, row in filtered_df.iterrows():
    st.markdown(f"**{row['Title']}** ({row['Source']}, {row['Publication Date']})")
    st.markdown(f"*Emotion:* {row['Emotion']} | *Theme:* {row['Theme']}")
    st.markdown(f"{row['Narrative']}")
    if pd.notna(row['URL']) and row['URL'].startswith("http"):
        st.markdown(f"[Read Article]({row['URL']})")
    st.markdown("---")