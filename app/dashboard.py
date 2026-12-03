"""Esqueleto do painel — Dados sintéticos para fins didáticos."""
from pathlib import Path
import sys
import pandas as pd
import streamlit as st
RAIZ=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(RAIZ/"src"))
from painelqa.graficos import heatmap
st.set_page_config(page_title="Atlas | Qualidade",layout="wide")
st.title("Projeto Atlas — painel de qualidade")
st.caption("Dados sintéticos para fins didáticos")
executivo,tecnico=st.tabs(["Executivo","Técnico"])
with executivo:
    st.info("TODO: apresente de 3 a 4 KPIs com meta, tendência e período de comparação.")
    # TODO: diferencie estoque de defeitos, taxas e médias ponderadas.
with tecnico:
    dados=pd.read_csv(RAIZ/"data/defeitos_sprint.csv",sep=";",comment="#")
    st.pyplot(heatmap(dados))
    st.info("TODO: inclua dispersão e filtros por módulo e sprint, tratando seleção vazia.")
    # TODO: deixe explícito quais gráficos respondem a cada filtro.
