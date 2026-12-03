"""Garante que data/casos_teste.json (usado pelos alunos e pelo dashboard) concorda com a referência Python."""
import json
import math
from pathlib import Path
import pytest
from painelqa import metricas

CASOS = json.loads((Path(__file__).resolve().parents[1] / "data/casos_teste.json").read_text(encoding="utf-8"))["casos"]
NOMES = {"densidadeDefeitos": "densidade_defeitos", "taxaFalha": "taxa_falha", "mediaTempos": "media_tempos",
         "mttd": "mttd", "mttr": "mttr", "nivelRisco": "nivel_risco"}

def decodificar(valor, dentro_de_lista=False):
    """Converte 'NaN', 'Infinity' e null (tempo ausente) para float."""
    if valor == "NaN" or valor is None:
        return float("nan")
    if valor == "Infinity":
        return float("inf")
    return [decodificar(v) for v in valor] if isinstance(valor, list) else valor

@pytest.mark.parametrize("caso", CASOS, ids=[f"{c['funcao']}{c['args']}" for c in CASOS])
def test_caso(caso):
    funcao = getattr(metricas, NOMES[caso["funcao"]])
    args = [decodificar(a) for a in caso["args"]]
    if caso.get("erro"):
        with pytest.raises(ValueError):
            funcao(*args)
    elif caso["esperado"] == "NaN":
        assert math.isnan(funcao(*args))
    else:
        assert funcao(*args) == pytest.approx(caso["esperado"])
