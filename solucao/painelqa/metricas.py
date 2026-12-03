"""KPIs do Projeto Atlas — dados sintéticos para fins didáticos."""
import math

def _numero(valor, nome):
    """Rejeita números não finitos e valores negativos."""
    if not math.isfinite(valor) or valor < 0:
        raise ValueError(f"{nome} deve ser finito e não negativo.")

def densidade_defeitos(defeitos, loc):
    """Retorna defeitos por mil linhas de código; LOC deve ser positivo."""
    _numero(defeitos, "Defeitos")
    _numero(loc, "LOC")
    if loc == 0:
        raise ValueError("LOC deve ser positivo.")
    return defeitos / loc * 1000

def taxa_falha(falhas, total):
    """Retorna a proporção de falhas entre 0 e 1; total deve ser positivo."""
    _numero(falhas, "Falhas")
    _numero(total, "Total")
    if total == 0 or falhas > total:
        raise ValueError("Total deve ser positivo e maior ou igual às falhas.")
    return falhas / total

def media_tempos(tempos, pesos):
    """Calcula média em horas ponderada por falhas; ignora linhas com peso zero.

    Sem eventos, retorna NaN. Tempos faltantes com peso positivo são inválidos.
    """
    tempos, pesos = list(tempos), list(pesos)
    if len(tempos) != len(pesos):
        raise ValueError("Tempos e pesos devem ter o mesmo tamanho.")
    soma = quantidade = 0
    for tempo, peso in zip(tempos, pesos):
        _numero(peso, "Peso")
        if peso == 0:
            continue
        _numero(tempo, "Tempo")
        soma += tempo * peso
        quantidade += peso
    return soma / quantidade if quantidade else float("nan")

def mttd(tempos, pesos):
    """Retorna tempo médio de detecção em horas, ponderado por falhas."""
    return media_tempos(tempos, pesos)

def mttr(tempos, pesos):
    """Retorna tempo médio de reparo em horas, ponderado por falhas."""
    return media_tempos(tempos, pesos)

def nivel_risco(probabilidade):
    """Baixo: p < 0,30; médio: 0,30 ≤ p < 0,60; alto: p ≥ 0,60."""
    _numero(probabilidade, "Probabilidade")
    if probabilidade > 1:
        raise ValueError("Probabilidade deve estar entre 0 e 1.")
    return "baixo" if probabilidade < .30 else "médio" if probabilidade < .60 else "alto"
