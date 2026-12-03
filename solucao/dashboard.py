"""Gabarito do painel — Dados sintéticos para fins didáticos."""
from pathlib import Path
import sys
import pandas as pd
import streamlit as st
RAIZ=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(RAIZ/"solucao"))
from painelqa.metricas import taxa_falha, mttd, mttr, densidade_defeitos
from painelqa.graficos import barras, heatmap, dispersao, tendencia, sobrevivencia
st.set_page_config(page_title="Atlas | Qualidade",layout="wide")
st.title("Projeto Atlas — painel de qualidade")
st.caption("Engenharia de Software com IA • Dados sintéticos para fins didáticos")
def ler(nome):
    """Carrega um dos CSVs didáticos com seu comentário de cabeçalho."""
    return pd.read_csv(RAIZ/"data"/nome,sep=";",comment="#")
modulos=ler("modulos.csv")
execucoes=ler("execucoes_teste.csv")
estoque=ler("defeitos_sprint.csv")
executivo,tecnico=st.tabs(["Executivo","Técnico"])
with executivo:
    st.subheader("Decisão: priorizar evidências em Autenticação")
    st.write("Autenticação passou de 12 para 14 defeitos abertos na última sprint. Priorize testes orientados a risco e investigação das falhas recorrentes.")
    datas=sorted(execucoes.data.unique())
    atual=execucoes[execucoes.data.isin(datas[-7:])]
    anterior=execucoes[execucoes.data.isin(datas[-14:-7])]
    st.caption(f"Execuções: {datas[-7]} a {datas[-1]} versus {datas[-14]} a {datas[-8]}. Metas didáticas; menor é melhor.")
    def indicadores(df):
        """Agrega taxas por execução e tempos por quantidade de falhas."""
        return [taxa_falha(df.falhas.sum(),df.total.sum())*100,
                mttd(df.mttd_h,df.falhas),mttr(df.mttr_h,df.falhas)]
    a,b=indicadores(atual),indicadores(anterior)
    colunas=st.columns(4)
    for col,nome,valor,antes,meta,unidade in zip(colunas,["Taxa de falha","MTTD","MTTR"],a,b,["≤ 5%","≤ 4 h","≤ 12 h"],["%","h","h"]):
        col.metric(nome,f"{valor:.2f} {unidade}",f"{valor-antes:+.2f} {'p.p.' if unidade=='%' else 'h'}",delta_color="inverse")
        col.caption(f"Meta: {meta}")
    ultimo=estoque[estoque.sprint==6].defeitos_abertos.sum()
    penultimo=estoque[estoque.sprint==5].defeitos_abertos.sum()
    colunas[3].metric("Defeitos abertos",int(ultimo),int(ultimo-penultimo),delta_color="inverse")
    colunas[3].caption("Meta: ≤ 25; sprint 6 versus 5")
    cobertura=(modulos.cobertura*modulos['loc']).sum()/modulos['loc'].sum()
    densidade=densidade_defeitos(modulos.defeitos.sum(),modulos['loc'].sum())
    st.caption(f"Retrato dos componentes: cobertura ponderada por LOC = {cobertura:.1%}; densidade = {densidade:.2f} defeitos/KLOC. Sem histórico para estimar tendência destes dois indicadores.")
    st.pyplot(tendencia(ler("historico_defeitos.csv")))
    st.write("A previsão usa somente cinco observações; mudanças de processo podem invalidar a tendência. A faixa sombreada indica o futuro, não um intervalo de confiança.")
with tecnico:
    selecao=st.multiselect("Módulos",sorted(modulos.modulo.unique()),default=sorted(modulos.modulo.unique()))
    intervalo=st.slider("Sprints",1,6,(1,6))
    if not selecao:
        st.info("Selecione ao menos um módulo para explorar os dados.")
    else:
        recorte=estoque[estoque.modulo.isin(selecao)&estoque.sprint.between(*intervalo)]
        st.pyplot(barras(modulos[modulos.modulo.isin(selecao)]))
        st.pyplot(heatmap(recorte))
        st.pyplot(dispersao(modulos[modulos.modulo.isin(selecao)]))
        st.caption("O filtro de sprint afeta apenas o heatmap. A dispersão usa o retrato estático dos componentes; PAY-091 tem cobertura de 60%, na fronteira do quadrante.")
        st.dataframe(modulos[modulos.modulo.isin(selecao)],hide_index=True)
    st.pyplot(sobrevivencia(ler("incidentes.csv")))
    st.caption("Sobrevivência global por versão, sem vínculo com os filtros. Marcas indicam censuras; faixas mostram intervalos de confiança de 95%.")
    st.write("Cobertura mostra onde testamos. Risco mostra onde ainda precisamos de evidência.")
