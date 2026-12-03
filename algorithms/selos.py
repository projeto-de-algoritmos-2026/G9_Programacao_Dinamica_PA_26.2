from typing import List, Optional, Tuple


def minimo_selos(selos: List[int], valor: int) -> Tuple[Optional[int], List[int]]:
    """
    Calcula a quantidade mínima de selos para atingir o valor alvo
    usando Programação Dinâmica Bottom-Up.
    Retorna (quantidade_minima, lista_de_selos_usados) ou (None, []) se impossível.
    """
    if valor < 0:
        return None, []
    if valor == 0:
        return 0, []

    inf = float("inf")
    dp = [inf] * (valor + 1)
    ultima_moeda = [-1] * (valor + 1)
    dp[0] = 0

    for v in range(1, valor + 1):
        for s in selos:
            if s <= v and dp[v - s] + 1 < dp[v]:
                dp[v] = dp[v - s] + 1
                ultima_moeda[v] = s

    if dp[valor] == inf:
        return None, []

    usados: List[int] = []
    atual = valor
    while atual > 0:
        s = ultima_moeda[atual]
        usados.append(s)
        atual -= s

    return int(dp[valor]), usados