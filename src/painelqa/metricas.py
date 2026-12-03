"""Implemente os KPIs; os contratos completos estão no README."""

def densidade_defeitos(defeitos, loc):
    """Retorna defeitos por mil linhas de código; LOC deve ser positivo."""
    # TODO: implemente a fórmula e valide os argumentos.
    raise NotImplementedError("Implemente densidade_defeitos na atividade 2.")

def taxa_falha(falhas, total):
    """Retorna a proporção de falhas entre 0 e 1; total deve ser positivo."""
    # TODO: implemente a fórmula e valide os argumentos.
    raise NotImplementedError("Implemente taxa_falha na atividade 2.")

def media_tempos(tempos, pesos):
    """Calcula média em horas ponderada por falhas; ignora linhas com peso zero.

Sem eventos, retorna NaN. Tempos faltantes com peso positivo são inválidos."""
    # TODO: implemente a fórmula e valide os argumentos.
    raise NotImplementedError("Implemente media_tempos na atividade 2.")

def mttd(tempos, pesos):
    """Retorna tempo médio de detecção em horas, ponderado por falhas."""
    # TODO: implemente a fórmula e valide os argumentos.
    raise NotImplementedError("Implemente mttd na atividade 2.")

def mttr(tempos, pesos):
    """Retorna tempo médio de reparo em horas, ponderado por falhas."""
    # TODO: implemente a fórmula e valide os argumentos.
    raise NotImplementedError("Implemente mttr na atividade 2.")

def nivel_risco(probabilidade):
    """Baixo: p < 0,30; médio: 0,30 ≤ p < 0,60; alto: p ≥ 0,60."""
    # TODO: implemente a fórmula e valide os argumentos.
    raise NotImplementedError("Implemente nivel_risco na atividade 2.")
