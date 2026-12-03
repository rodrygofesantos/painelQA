"""Contratos e casos de borda das métricas do Projeto Atlas."""
import math
import pytest
from painelqa.metricas import densidade_defeitos, taxa_falha, media_tempos, mttd, mttr, nivel_risco

def test_densidade():
    assert densidade_defeitos(18,12000) == pytest.approx(1.5)
    assert densidade_defeitos(0,100) == 0

def test_taxa_agregada():
    # Agregue numeradores e denominadores; não tire média simples de percentuais.
    assert taxa_falha(10+9,100+900) == pytest.approx(.019)

@pytest.mark.parametrize("funcao",[media_tempos,mttd,mttr])
def test_tempos(funcao):
    assert funcao([2,8,float("nan")],[3,1,0]) == pytest.approx(3.5)
    assert math.isnan(funcao([],[]))
    assert math.isnan(funcao([float("nan")],[0]))

@pytest.mark.parametrize("prob,esperado",[(0,"baixo"),(.299,"baixo"),(.3,"médio"),(.599,"médio"),(.6,"alto"),(1,"alto")])
def test_risco(prob,esperado):
    assert nivel_risco(prob) == esperado

@pytest.mark.parametrize("funcao,args",[
    (densidade_defeitos,(1,0)),(densidade_defeitos,(-1,100)),(densidade_defeitos,(1,-2)),
    (taxa_falha,(1,0)),(taxa_falha,(2,1)),(taxa_falha,(-1,2)),
    (nivel_risco,(-.1,)),(nivel_risco,(1.1,)),(nivel_risco,(float("nan"),)),
    (densidade_defeitos,(float("inf"),10)),(taxa_falha,(1,float("inf"))),
    (media_tempos,([1],[1,2])),(mttd,([float("nan")],[1])),
    (mttr,([-1],[1])),(media_tempos,([1],[-1]))])
def test_entradas_invalidas(funcao,args):
    with pytest.raises(ValueError):
        funcao(*args)
