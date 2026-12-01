"""Testes da análise de tendência.  Uso: python3 -m unittest analise/test_tendencia.py"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tendencia as t  # noqa: E402


class TestRegressao(unittest.TestCase):
    def test_reta_perfeita(self):
        x = list(range(6))
        y = [90 - 2 * xi for xi in x]
        r = t.regressao(x, y)
        self.assertAlmostEqual(r["a"], 90)
        self.assertAlmostEqual(r["b"], -2)
        self.assertAlmostEqual(r["r2"], 1)
        self.assertAlmostEqual(r["desvio"], 0)

    def test_meses_ate_limite(self):
        # reta 90 - 2x no mês 5 (valor 80): chega a 50 no mês 20, faltam 15
        self.assertAlmostEqual(t.meses_ate(50, 90, -2, 5), 15)
        self.assertIsNone(t.meses_ate(50, 90, 0.5, 5))


class TestIndice(unittest.TestCase):
    def isa(self, disp, alarmes, falhas, dias_prev):
        linha = {"disponibilidade_pct": disp, "alarmes": alarmes, "falhas": falhas,
                 "dias_desde_preventiva": dias_prev}
        return t.calcular_isa(t.componentes(linha))

    def test_exemplos_da_secao_4(self):
        # Mesmos casos do índice: D, alarmes, falhas e dias de atraso
        self.assertAlmostEqual(self.isa(708 / 720 * 100, 1, 0, 182), 96.83, places=2)
        self.assertAlmostEqual(self.isa(90, 5, 2, 182 + 15), 68.00, places=2)
        self.assertAlmostEqual(self.isa(50, 9, 5, 182 + 45), 22.50, places=2)

    def test_condicao_sem_arredondar(self):
        self.assertEqual(t.condicao(79.995), "Atenção")
        self.assertEqual(t.condicao(80), "Normal")
        self.assertEqual(t.condicao(49.99), "Crítica")


class TestBase(unittest.TestCase):
    """O gabarito da base (cenario_simulado) confere o comportamento das regras."""

    @classmethod
    def setUpClass(cls):
        cls.res = {r["ativo"]["ativo_id"]: r for r in t.analisar(*t.carregar())}

    def test_normais_sem_alerta_de_tendencia(self):
        for r in self.res.values():
            if r["ativo"]["cenario_simulado"] == "normal":
                self.assertEqual(r["alerta"], "sem alerta", r["ativo"]["ativo_id"])

    def test_degradacao_apontada_antes_de_ficar_critica(self):
        apontados = [i for i, r in self.res.items()
                     if r["ativo"]["cenario_simulado"] == "degradacao"
                     and r["alerta"].startswith("programar")]
        self.assertEqual(sorted(apontados), ["CBX-001", "CFTV-002", "SAT-002", "SCA-002"])

    def test_pmv002_ja_critico(self):
        self.assertEqual(self.res["PMV-002"]["condicao"], "Crítica")

    def test_exemplo_sat002(self):
        g = self.res["SAT-002"]["reg"]
        self.assertAlmostEqual(g["b"], -2.37, places=2)
        self.assertAlmostEqual(self.res["SAT-002"]["meses_ate_50"], 5.1, places=1)


if __name__ == "__main__":
    unittest.main()
