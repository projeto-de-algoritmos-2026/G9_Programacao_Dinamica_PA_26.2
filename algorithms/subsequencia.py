from typing import List, Tuple


def longest_common_subsequence(s1: str, s2: str) -> Tuple[int, str, List[List[int]]]:
    """
    Encontra a Subsequência Comum Mais Longa (LCS) entre duas strings.
    Retorna (tamanho, subsequencia, matriz_dp).
    Complexidade: O(m * n) em tempo e espaço.
    """
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    # Reconstrução da subsequência
    lcs: List[str] = []
    i, j = m, n
    while i > 0 and j > 0:
        if s1[i - 1] == s2[j - 1]:
            lcs.append(s1[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] > dp[i][j - 1]:
            i -= 1
        else:
            j -= 1

    lcs.reverse()
    return dp[m][n], "".join(lcs), dp