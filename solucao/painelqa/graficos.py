"""Gráficos do Projeto Atlas — dados sintéticos para fins didáticos."""
import matplotlib.pyplot as plt
import seaborn as sns

CORES = {"baixo": "#287D8E", "médio": "#B78016", "alto": "#C44747"}

def heatmap(dados):
    """Mostra defeitos abertos por módulo e sprint, sem somar estoques."""
    tabela = dados.pivot(index="modulo", columns="sprint", values="defeitos_abertos")
    fig, ax = plt.subplots(figsize=(9, 4))
    sns.heatmap(tabela, annot=True, fmt="d", cmap="YlOrRd", vmin=0, vmax=14,
                cbar_kws={"label": "Defeitos abertos"}, ax=ax)
    ax.set(title="Atlas: evolução dos defeitos abertos", xlabel="Sprint", ylabel="Módulo")
    fig.tight_layout()
    return fig

from matplotlib.patches import Patch
from sklearn.linear_model import LinearRegression
from lifelines import KaplanMeierFitter
from painelqa.metricas import nivel_risco
import numpy as np

def barras(dados):
    """Ordena componentes pela probabilidade sintética de defeito."""
    ordenados = dados.sort_values("prob_defeito")
    fig, ax = plt.subplots(figsize=(9, 6))
    ax.barh(ordenados.module_id, ordenados.prob_defeito,
            color=[CORES[nivel_risco(p)] for p in ordenados.prob_defeito])
    ax.set(xlim=(0,1), xlabel="Probabilidade de defeito prevista", ylabel="Componente",
           title="Atlas: priorização pela probabilidade de defeito")
    ax.legend(handles=[Patch(color=c, label=r.capitalize()) for r,c in CORES.items()], title="Risco")
    fig.tight_layout()
    return fig

def dispersao(dados):
    """Destaca probabilidade ≥ 60% e cobertura < 60%, com três cores de risco."""
    fig, ax = plt.subplots(figsize=(8,5))
    ax.fill_between([.6,1],0,.6,color="gray",alpha=.12)
    for risco, cor in CORES.items():
        grupo=dados[dados.prob_defeito.map(nivel_risco)==risco]
        ax.scatter(grupo.prob_defeito,grupo.cobertura,c=cor,label=risco.capitalize(),s=70)
    for _, linha in dados[dados.module_id.isin(["PAY-091","AUTH-002","ORD-114","REP-045"])].iterrows():
        ax.annotate(linha.module_id,(linha.prob_defeito,linha.cobertura),xytext=(4,5),textcoords="offset points",fontsize=8)
    ax.axvline(.6,color="gray",linestyle=":")
    ax.axhline(.6,color="gray",linestyle=":")
    ax.text(.62,.08,"Alto risco e baixa cobertura",fontsize=9)
    ax.set(xlim=(0,1),ylim=(0,1),xlabel="Probabilidade de defeito prevista",ylabel="Cobertura de código",
           title="Cobertura e risco: onde falta evidência?")
    ax.legend(title="Risco")
    fig.tight_layout()
    return fig

def tendencia(dados):
    """Extrapola três períodos e separa visualmente observações e previsão."""
    modelo=LinearRegression().fit(dados[["periodo"]].to_numpy(),dados.defeitos)
    futuros=np.arange(6,9)
    previstos=modelo.predict(futuros.reshape(-1,1)).clip(min=0)
    fig,ax=plt.subplots(figsize=(8,4))
    ax.plot(dados.periodo,dados.defeitos,"o-",color="#287D8E",label="Observado")
    ax.plot(futuros,previstos,"o--",color="#B78016",label="Previsão linear")
    ax.axvspan(5.5,8.5,color="gray",alpha=.12,label="Janela de previsão (não é intervalo de confiança)")
    ax.set(xlabel="Período",ylabel="Defeitos",title="Tendência exploratória: apenas cinco observações",ylim=(0,30),xticks=range(1,9))
    ax.legend(fontsize=8)
    fig.tight_layout()
    return fig

def sobrevivencia(dados):
    """Estima a probabilidade de permanecer sem falha, com censura à direita."""
    fig,ax=plt.subplots(figsize=(8,4))
    for versao,grupo in dados.groupby("versao"):
        km=KaplanMeierFitter(label=f"Versão {versao}")
        km.fit(grupo.semana,event_observed=grupo.falhou)
        km.plot_survival_function(ax=ax,ci_show=True,show_censors=True)
    ax.set(xlim=(0,16),ylim=(0,1),xlabel="Tempo até a falha (semanas)",ylabel="Probabilidade de permanecer sem falha",
           title="Kaplan-Meier: versões do Atlas")
    fig.tight_layout()
    return fig
