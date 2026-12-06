import unittest

from algorithms.bellman_ford import bellman_ford, reconstruir_caminho
from algorithms.selos import minimo_selos
from algorithms.subsequencia import longest_common_subsequence
from algorithms.weighted_interval import weighted_interval_scheduling


class TestProgramacaoDinamica(unittest.TestCase):
    # --- Testes: Problema dos Selos ---
    def test_selos_solucao_otima(self):
        qtd, usados = minimo_selos([1, 3, 4], 6)
        self.assertEqual(qtd, 2)
        self.assertEqual(sum(usados), 6)

    def test_selos_casos_borda(self):
        self.assertEqual(minimo_selos([1, 3, 4], 0), (0, []))
        self.assertEqual(minimo_selos([1, 3, 4], -5), (None, []))

        qtd, usados = minimo_selos([4, 6], 5)
        self.assertIsNone(qtd)
        self.assertEqual(usados, [])

    def test_weighted_interval_solucao_otima(self):
        intervalos = [
            (1, 3, 5),
            (2, 5, 6),
            (4, 6, 5),
            (6, 7, 4),
            (5, 8, 11),
            (7, 9, 2),
        ]
        peso, escolhidos = weighted_interval_scheduling(intervalos)
        self.assertEqual(peso, 17)
        self.assertEqual(escolhidos, [(2, 5, 6), (5, 8, 11)])

    def test_weighted_interval_vazio_e_unitario(self):
        self.assertEqual(weighted_interval_scheduling([]), (0, []))
        self.assertEqual(weighted_interval_scheduling([(2, 5, 10)]), (10, [(2, 5, 10)]))

    def test_lcs_sequencia_comum(self):
        tam, subseq, dp = longest_common_subsequence("AGGTAB", "GXTXAYB")
        self.assertEqual(tam, 4)
        self.assertEqual(subseq, "GTAB")
        self.assertEqual(len(dp), 7)
        self.assertEqual(len(dp[0]), 8)

    def test_lcs_casos_borda(self):
        self.assertEqual(longest_common_subsequence("", "ABC")[:2], (0, ""))
        self.assertEqual(longest_common_subsequence("ABC", "DEF")[:2], (0, ""))
        self.assertEqual(longest_common_subsequence("ABCD", "ABCD")[:2], (4, "ABCD"))

    def test_bellman_ford_caminho_minimo(self):
        vertices = ["A", "B", "C", "D", "E"]
        arestas = [
            ("A", "B", -1),
            ("A", "C", 4),
            ("B", "C", 3),
            ("B", "D", 2),
            ("B", "E", 2),
            ("D", "B", 1),
            ("D", "C", 5),
            ("E", "D", -3),
        ]
        ciclo, dist, pred = bellman_ford(vertices, arestas, "A")
        self.assertFalse(ciclo)
        self.assertEqual(dist["D"], -2)
        self.assertEqual(reconstruir_caminho(pred, "A", "D"), ["A", "B", "E", "D"])

    def test_bellman_ford_ciclo_negativo_e_inalcancavel(self):
        ciclo, dist, pred = bellman_ford(["A", "B", "C"], [("A", "B", 2)], "A")
        self.assertFalse(ciclo)
        self.assertEqual(dist["C"], float("inf"))
        self.assertEqual(reconstruir_caminho(pred, "A", "C"), [])

        ciclo_neg, _, _ = bellman_ford(
            ["A", "B"],
            [("A", "B", -1), ("B", "A", -1)],
            "A",
        )
        self.assertTrue(ciclo_neg)


if __name__ == "__main__":
    unittest.main()