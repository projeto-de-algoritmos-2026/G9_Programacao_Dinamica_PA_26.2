from bisect import bisect_right
from typing import List, Tuple

# Formato do intervalo: (inicio, fim, peso)
Intervalo = Tuple[int, int, int]


def weighted_interval_scheduling(intervalos: List[Intervalo]) -> Tuple[int, List[Intervalo]]:
    """
    Resolve o Weighted Interval Scheduling em O(n log n).
    Retorna o peso máximo total e a lista de intervalos selecionados.
    """
    if not intervalos:
        return 0, []

    ordenados = sorted(intervalos, key=lambda x: x[1])
    n = len(ordenados)
    fins = [item[1] for item in ordenados]

    # p[j] guarda o índice (1-based) do último intervalo compatível com o intervalo j
    p = [0] * (n + 1)
    for j in range(1, n + 1):
        inicio_j = ordenados[j - 1][0]
        p[j] = bisect_right(fins, inicio_j)

    dp = [0] * (n + 1)
    for j in range(1, n + 1):
        peso_j = ordenados[j - 1][2]
        dp[j] = max(peso_j + dp[p[j]], dp[j - 1])

    # Reconstrução da solução ótima
    selecionados: List[Intervalo] = []
    j = n
    while j > 0:
        peso_j = ordenados[j - 1][2]
        if peso_j + dp[p[j]] >= dp[j - 1]:
            selecionados.append(ordenados[j - 1])
            j = p[j]
        else:
            j -= 1

    selecionados.reverse()
    return dp[n], selecionados