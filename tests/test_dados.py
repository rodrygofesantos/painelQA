"""Confere os números de referência do enunciado diretamente nos CSVs."""
from pathlib import Path
import pandas as pd
import pytest
from lifelines import KaplanMeierFitter
from painelqa.metricas import taxa_falha, mttd, mttr, densidade_defeitos

RAIZ = Path(__file__).resolve().parents[1]
ler = lambda nome: pd.read_csv(RAIZ / "data" / f"{nome}.csv", sep=";", comment="#")

def test_contagens():
    assert [len(ler(n)) for n in ["modulos", "defeitos_sprint", "historico_defeitos", "incidentes", "execucoes_teste"]] == [14, 24, 5, 72, 168]

def test_estoque_por_sprint():
    assert ler("defeitos_sprint").groupby("sprint").defeitos_abertos.sum().tolist() == [7, 12, 15, 21, 27, 31]

def test_kpis_ultimos_sete_dias():
    e = ler("execucoes_teste")
    datas = sorted(e.data.unique())
    a, b = e[e.data.isin(datas[-7:])], e[e.data.isin(datas[-14:-7])]
    assert taxa_falha(a.falhas.sum(), a.total.sum()) * 100 == pytest.approx(6.613, abs=1e-3)
    assert mttd(a.mttd_h, a.falhas) == pytest.approx(5.1546, abs=1e-4)
    assert mttr(a.mttr_h, a.falhas) == pytest.approx(13.4850, abs=1e-4)
    assert taxa_falha(b.falhas.sum(), b.total.sum()) * 100 == pytest.approx(6.036, abs=1e-3)

def test_contexto_estatico():
    m = ler("modulos")
    assert (m.cobertura * m["loc"]).sum() / m["loc"].sum() == pytest.approx(0.6630, abs=1e-4)
    assert densidade_defeitos(m.defeitos.sum(), m["loc"].sum()) == pytest.approx(1.7484, abs=1e-4)

@pytest.mark.parametrize("versao,esperado", [("atual", 21 / 36), ("anterior", 19 / 36)])
def test_kaplan_meier_semana_16(versao, esperado):
    g = ler("incidentes").query("versao == @versao")
    km = KaplanMeierFitter().fit(g.semana, g.falhou)
    assert km.survival_function_at_times(16).iloc[0] == pytest.approx(esperado)
