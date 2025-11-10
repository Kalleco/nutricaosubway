from collections import defaultdict
from pathlib import Path
import sqlite3

import streamlit as st
import altair as alt
import pandas as pd


st.title("🥪 Tabela de Nutrição do Subway")
st.write("Veja quais lanches são considerados de alta ou baixa caloria por categoria.")

# Carregar dados
df = pd.read_csv("NutricaoSubway.csv")

# Selecionar categoria
categorias = df["Category"].unique().tolist()
categoria_selecionada = st.selectbox("Escolha uma categoria:", categorias)

# Filtrar por categoria
df_cat = df[df["Category"] == categoria_selecionada]

st.subheader(f"Categoria selecionada: {categoria_selecionada}")

# --- 🔥 Filtro de calorias ---
min_cal, max_cal = int(df_cat["Calories"].min()), int(df_cat["Calories"].max())

faixa_calorias = st.slider(
    "Selecione a faixa de calorias:",
    min_value=min_cal,
    max_value=max_cal,
    value=(min_cal, max_cal)
)

# Aplicar filtro de calorias
df_filtrado = df_cat[(df_cat["Calories"] >= faixa_calorias[0]) & (df_cat["Calories"] <= faixa_calorias[1])]

st.bar_chart(df_filtrado, x="Item", y="Calories")

# --- 📦 Checkboxes extras ---
col1, col2 = st.columns(2)

with col1:
    if st.checkbox("🔝 Mostrar item com MAIOR caloria", value=False):
        item_max = df_cat.loc[df_cat["Calories"].idxmax()]
        st.success(f"**{item_max['Item']}** — {item_max['Calories']} kcal")

with col2:
    if st.checkbox("🔻 Mostrar item com MENOR caloria", value=False):
        item_min = df_cat.loc[df_cat["Calories"].idxmin()]
        st.info(f"**{item_min['Item']}** — {item_min['Calories']} kcal")


if st.checkbox("📋 Mostrar tabela completa da categoria"):
    st.dataframe(df_filtrado)
