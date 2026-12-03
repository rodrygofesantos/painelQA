"""Consolida os CSVs em data/atlas_dados.json, para colar ou anexar em uma plataforma de IA.

Dados sintéticos para fins didáticos. Valores ausentes viram null.
"""
import json
from pathlib import Path
import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
ARQUIVOS = {
    "modulos": "modulos.csv",
    "defeitos_sprint": "defeitos_sprint.csv",
    "historico_defeitos": "historico_defeitos.csv",
    "incidentes": "incidentes.csv",
    "execucoes_teste": "execucoes_teste.csv",
}

def exportar():
    """Lê cada CSV (sep=';', comment='#') e grava um único JSON compacto."""
    saida = {"aviso": "Dados sintéticos para fins didáticos"}
    for chave, nome in ARQUIVOS.items():
        tabela = pd.read_csv(RAIZ / "data" / nome, sep=";", comment="#")
        saida[chave] = json.loads(tabela.to_json(orient="records", force_ascii=False))
    destino = RAIZ / "data/atlas_dados.json"
    destino.write_text(json.dumps(saida, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    return destino

if __name__ == "__main__":
    print(f"Arquivo criado: {exportar()}")
