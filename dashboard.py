# dashboard.py
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.set_page_config(page_title="Dashboard Forbes 2000", layout="wide")

# Carregar os dados
df = pd.read_csv("output/forbes_2000_processed.csv")

# Colunas numéricas que precisam ser convertidas
num_cols = ["Revenue_in_millions_USD", "Profit ($B)", "Assets ($B)", "Market Value ($B)"]
for col in num_cols:
    df[col] = pd.to_numeric(df[col].astype(str).str.replace(",", "").str.strip(), errors="coerce")

# Normalizar tamanho das bolinhas
df["Revenue_Size"] = np.log1p(df["Revenue_in_millions_USD"])  # log(1 + x)

st.sidebar.title("Filtros")
setores = df["Industry"].unique().tolist()
selected_setor = st.sidebar.multiselect("Setor", setores, default=setores)

anos = df.get("Year", [2025])  # Caso a coluna 'Year' exista
selected_ano = st.sidebar.selectbox("Ano", anos)

# Filtrar dados
filtered_df = df[df["Industry"].isin(selected_setor)]
if "Year" in df.columns:
    filtered_df = filtered_df[df["Year"] == selected_ano]

# Métricas principais
st.subheader("Indicadores")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Empresas", len(filtered_df))
col2.metric("Receita Total (M USD)", f"{filtered_df['Revenue_in_millions_USD'].sum():,.2f}")
col3.metric("Lucro Total ($B)", f"{filtered_df['Profit ($B)'].sum():,.2f}")
col4.metric("Valor de Mercado Total ($B)", f"{filtered_df['Market Value ($B)'].sum():,.2f}")

# Gráfico Receita vs Lucro
fig1 = px.bar(
    filtered_df.sort_values("Revenue_in_millions_USD", ascending=False),
    x="Name",
    y="Revenue_in_millions_USD",
    color="Industry",
    hover_data=["Profit ($B)", "Market Value ($B)"],
    title="Receita por Empresa"
)
st.plotly_chart(fig1, use_container_width=True)

# Gráfico Lucro vs Valor de Mercado
fig2 = px.scatter(
    filtered_df,
    x="Market Value ($B)",
    y="Profit ($B)",
    size="Revenue_Size",  # tamanho normalizado
    color="Industry",
    hover_data=["Name"],
    title="Lucro vs Valor de Mercado",
    size_max=15  # bolinhas menores
)
st.plotly_chart(fig2, use_container_width=True)
