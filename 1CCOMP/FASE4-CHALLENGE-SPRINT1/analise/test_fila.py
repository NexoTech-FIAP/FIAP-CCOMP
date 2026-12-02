"""Testes da fila de manutenção.  Uso: python3 -m unittest analise/test_fila.py"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fila  # noqa: E402
import tendencia as t  # noqa: E402


class TestAcao(unittest.TestCase):
    def test_matriz(self):
        self.assertEqual(fila.acao("Normal", "alta"), "Monitorar")
        self.assertEqual(fila.acao("Atenção", "baixa"), "Inspecionar")
        self.assertEqual(fila.acao("Atenção", "média"), "Programar manutenção")
        self.assertEqual(fila.acao("Crítica", "baixa"), "Priorizar atendimento")

    def test_ocorrencia_grave_vence_isa_alto(self):
        self.assertEqual(fila.acao("Normal", "baixa", grave=True), "Priorizar atendimento")

    def test_tendencia_so_aumenta_a_urgencia(self):
        alerta = "programar manutenção antes do limite"
        self.assertEqual(fila.acao("Atenção", "baixa", alerta), "Programar manutenção")
        self.assertEqual(fila.acao("Atenção", "alta", alerta),
                         "Programar manutenção com maior urgência")
        self.assertEqual(fila.acao("Atenção", "média", "variação alta: inspecionar"),
                         "Programar manutenção")

    def test_risco_iminente_sobe_um_nivel(self):
        alerta = "risco iminente: sobe um nível"
        self.assertEqual(fila.acao("Atenção", "baixa", alerta), "Programar manutenção")
        self.assertEqual(fila.acao("Atenção", "alta", alerta), "Priorizar atendimento")
        self.assertEqual(fila.acao("Crítica", "alta", alerta), "Priorizar atendimento")


class TestFilaDaBase(unittest.TestCase):
    def test_ordem(self):
        ordem = [f["ativo"]["ativo_id"] for f in fila.montar(t.analisar(*t.carregar()))
                 if f["acao"] != "Monitorar"]
        self.assertEqual(ordem, ["PMV-002", "CBX-001", "CFTV-002", "SCA-002", "CFTV-004",
                                 "PMV-003", "CFTV-005", "SAT-002", "CBX-002"])


if __name__ == "__main__":
    unittest.main()
