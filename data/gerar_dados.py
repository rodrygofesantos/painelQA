"""Dados sintéticos para fins didáticos. Geração reproduzível com semente 42."""
from pathlib import Path
import numpy as np
import pandas as pd

PASTA = Path(__file__).resolve().parent
MODULOS = ["Autenticação", "Pagamentos", "Pedidos", "Relatórios"]

def salvar(nome, linhas):
    """Salva um CSV separado por ponto e vírgula com aviso de origem."""
    with (PASTA / nome).open("w", encoding="utf-8", newline="") as arquivo:
        arquivo.write("# Dados sintéticos para fins didáticos\n")
        pd.DataFrame(linhas).to_csv(arquivo, sep=";", index=False)

def gerar():
    """Recria todos os dados sem depender do diretório de execução."""
    rng = np.random.default_rng(42)
    registros = [
        ["PAY-091", "Pagamentos", 12000, .60, .75, 18],
        ["ORD-114", "Pedidos", 9000, .70, .55, 8],
        ["REP-045", "Relatórios", 6000, .45, .25, 3],
        ["AUTH-002", "Autenticação", 10000, .55, .65, 21],
    ]
    for i, prob in enumerate([.12, .22, .29, .35, .43, .51, .58, .64, .78, .88]):
        registros.append([f"SUB-{i+1:03}", MODULOS[i % 4], int(rng.integers(1000, 7000)),
                          round(float(rng.uniform(.35, .95)), 2), prob, int(rng.integers(1, 15))])
    salvar("modulos.csv", pd.DataFrame(registros, columns=["module_id", "modulo", "loc", "cobertura", "prob_defeito", "defeitos"]))
    contagens = [[3,5,8,9,12,14], [2,4,4,7,9,10], [1,1,2,3,3,4], [1,2,1,2,3,3]]
    salvar("defeitos_sprint.csv", [dict(modulo=m, sprint=s, defeitos_abertos=n)
           for m, valores in zip(MODULOS, contagens) for s,n in enumerate(valores, 1)])
    salvar("historico_defeitos.csv", dict(periodo=range(1,6), defeitos=[22,19,24,17,15]))
    # 36 unidades por versão: censuras administrativas somente na semana 16.
    # 15 falhas na atual: S(16)=21/36=58,33%; 17 na anterior: 19/36=52,78%.
    incidentes=[]
    for versao, falhas in [("anterior",17), ("atual",15)]:
        semanas = rng.integers(1,16,size=falhas).tolist() + [16]*(36-falhas)
        incidentes.extend(dict(versao=versao, semana=s, falhou=int(i<falhas)) for i,s in enumerate(semanas))
    salvar("incidentes.csv", incidentes)
    execucoes=[]
    for dia in pd.date_range("2026-01-05", periods=42):
        for m in MODULOS:
            total=int(rng.integers(80,201))
            falhas=int(rng.binomial(total, .10 if m=="Autenticação" else .05))
            execucoes.append(dict(data=dia.date().isoformat(),modulo=m,total=total,falhas=falhas,
                mttd_h=round(float(rng.uniform(1,8)),2) if falhas else None,
                mttr_h=round(float(rng.uniform(3,24)),2) if falhas else None))
    salvar("execucoes_teste.csv", execucoes)

if __name__ == "__main__":
    gerar()
    print("Dados sintéticos para fins didáticos gerados com semente 42.")
