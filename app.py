from calculo_juros import backtest, selic_acumulada
from formatter import formatar_RS, porcentagem

import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="My App",
    page_icon="📊",
    layout="centered", # Options: "centered" or "wide"
    initial_sidebar_state="expanded"
)

st.title("Simulação de Investimento SELIC")
deposito: int = st.number_input("Digite o aporte Mensal", 100, 1000)
st.divider()

df_juros = pd.read_csv("juros.csv",sep=';',decimal=',')
df_juros = df_juros.rename(columns={'valor':'taxa'})
df_juros['taxa'] = df_juros['taxa'] / 100
df_juros["data"] = pd.to_datetime(df_juros["data"])
df_juros['taxa_acumulada'] = df_juros['taxa'].rolling(12).apply(selic_acumulada)
df: pd.DataFrame = backtest(df_juros,deposito)

ultima_linha = df.iloc[-1]
saldo = ultima_linha['saldo_final']
rendimento = ultima_linha['rendimento_acumulado']
aporte = ultima_linha['aportes']
pct_rendimento = rendimento / saldo
media_rendimento_mensal = df.iloc[-6:]["rendimento"].mean()

df_chart = df.set_index("data").resample("YE")[["saldo_final","rendimento_acumulado"]].max().reset_index()

col1, col2, col3 = st.columns(3)
col2.metric("Saldo Final",formatar_RS(saldo))
col1.metric("Aporte Total", formatar_RS(aporte))
col3.metric("% Rendimento", porcentagem(pct_rendimento))
st.metric("Rendimento Mensal (Média 6 meses)", formatar_RS(media_rendimento_mensal))


st.header("Saldo x Rendimento - Histórico",)
st.area_chart(df_chart,x="data",y=["saldo_final","rendimento_acumulado"])

# selic acumulada de 12 meses
st.header("SELIC Histórica (Acumulado 12m)")
st.bar_chart(df_juros,x='data',y='taxa_acumulada')