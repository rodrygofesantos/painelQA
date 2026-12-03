"""Gera solucao/dashboard.html a partir do modelo, embutindo dados e casos de teste.

Dados sintéticos para fins didáticos. Execute após python scripts/exportar_dados.py.
"""
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]

def montar():
    """Substitui os marcadores do modelo pelos JSONs de data/."""
    modelo = (RAIZ / "solucao/dashboard.template.html").read_text(encoding="utf-8")
    dados = (RAIZ / "data/atlas_dados.json").read_text(encoding="utf-8")
    casos = (RAIZ / "data/casos_teste.json").read_text(encoding="utf-8")
    saida = modelo.replace("/*DADOS*/null", dados.strip()).replace("/*CASOS*/null", casos.strip())
    destino = RAIZ / "solucao/dashboard.html"
    destino.write_text(saida, encoding="utf-8")
    return destino

if __name__ == "__main__":
    print(f"Gabarito criado: {montar()}")
