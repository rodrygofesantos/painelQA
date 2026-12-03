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
st.caption("Engenharia de Software com IA • Dados sintéticos para fins didáticos")
with st.expander("Como construir este painel com IA"):
    st.markdown("Siga **docs/roteiro_ia.md**, um prompt por vez. Comece pelas métricas, depois construa as abas Técnico e Executivo. Registre suas verificações em **REGISTRO_IA.md**.")
executivo,tecnico=st.tabs(["Executivo","Técnico"])
with executivo:
    st.info("Etapas 5 e 6: construa com IA os quatro KPIs com metas e tendências e acrescente a previsão.")
    # TODO: diferencie estoque de defeitos, taxas e médias ponderadas.
with tecnico:
    dados=pd.read_csv(RAIZ/"data/defeitos_sprint.csv",sep=";",comment="#")
    st.pyplot(heatmap(dados))
    st.info("Etapas 3, 4 e 7: acrescente barras, dispersão, filtros e Kaplan-Meier com apoio da IA. Teste também a seleção vazia.")
    # TODO: deixe explícito quais gráficos respondem a cada filtro.
