"""Gera comparações visuais com dados sintéticos para fins didáticos."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
RAIZ=Path(__file__).resolve().parents[1]

def gerar():
    """Compara eixo truncado, arco-íris e contagem sem denominador."""
    pasta=RAIZ/"docs/imagens"
    pasta.mkdir(exist_ok=True)
    dados=pd.read_csv(RAIZ/"data/defeitos_sprint.csv",sep=";",comment="#")
    for nome in ["eixo", "cores", "vaidade"]:
        fig,axes=plt.subplots(1,2,figsize=(11,4))
        if nome=="eixo":
            for ax in axes:
                ax.bar(["Sprint 5","Sprint 6"],[12,14],color="#C44747")
                ax.set_ylabel("Defeitos abertos em Autenticação")
            axes[0].set_ylim(11,15)
            axes[1].set_ylim(0,15)
        elif nome=="cores":
            serie=dados[dados.modulo=="Autenticação"]
            for ax,cores in zip(axes,[plt.cm.rainbow([0,.2,.4,.6,.8,1]),"#C44747"]):
                ax.bar(serie.sprint,serie.defeitos_abertos,color=cores)
                ax.set(xlabel="Sprint",ylabel="Defeitos abertos em Autenticação",ylim=(0,16))
        else:
            # Exemplo adicional: dobrar volume não implica melhorar a qualidade.
            axes[0].bar(["Antes","Depois"],[100,200],color="#287D8E")
            axes[0].set_ylabel("Testes executados")
            axes[1].bar(["Antes (10/100)","Depois (30/200)"],[10,15],color="#C44747")
            axes[1].axhline(5,color="gray",linestyle="--",label="Meta: ≤ 5%")
            axes[1].set(ylabel="Taxa de falha (%)",ylim=(0,20))
            axes[1].legend()
        axes[0].set_title("Errado: apresentação enganosa")
        axes[1].set_title("Certo: contexto para a decisão")
        fig.suptitle("Dados sintéticos para fins didáticos")
        fig.tight_layout()
        fig.savefig(pasta/f"{nome}.png",dpi=140)
        plt.close(fig)

if __name__=="__main__":
    gerar()
