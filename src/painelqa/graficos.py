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


def barras(dados):
    """Crie barras horizontais ordenadas com cores de risco."""
    # TODO: implemente a atividade correspondente.
    raise NotImplementedError("Implemente o gráfico barras.")

def dispersao(dados):
    """Relacione probabilidade de defeito e cobertura."""
    # TODO: implemente a atividade correspondente.
    raise NotImplementedError("Implemente o gráfico dispersao.")

def tendencia(dados):
    """Separe histórico e previsão com janela sombreada."""
    # TODO: implemente a atividade correspondente.
    raise NotImplementedError("Implemente o gráfico tendencia.")

def sobrevivencia(dados):
    """Compare versões usando Kaplan-Meier e censuras."""
    # TODO: implemente a atividade correspondente.
    raise NotImplementedError("Implemente o gráfico sobrevivencia.")
