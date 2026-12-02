#!/usr/bin/env python3
"""Fila de manutenção: ação recomendada e ordem de atendimento (seção 6 do README).

Uso:  python3 analise/fila.py

Junta a condição do ISA, a criticidade do cadastro, o alerta de tendência e o
estado operacional na regra única da seção 6.4. Só usa a biblioteca padrão.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tendencia as t  # noqa: E402

# Ações da mais urgente para a menos urgente; a posição na lista é o nível.
ACOES = ["Priorizar atendimento", "Programar manutenção com maior urgência",
         "Programar manutenção", "Inspecionar", "Monitorar"]
CRITICIDADES = ["alta", "média", "baixa"]

# Matriz condição × criticidade (seção 6.4)
MATRIZ = {
    ("Normal", "baixa"): "Monitorar",
    ("Normal", "média"): "Monitorar",
    ("Normal", "alta"): "Monitorar",
    ("Atenção", "baixa"): "Inspecionar",
    ("Atenção", "média"): "Programar manutenção",
    ("Atenção", "alta"): "Programar manutenção com maior urgência",
    ("Crítica", "baixa"): "Priorizar atendimento",
    ("Crítica", "média"): "Priorizar atendimento",
    ("Crítica", "alta"): "Priorizar atendimento",
}


def ocorrencia_grave(ativo):
    """Na base, a ocorrência grave é a falha em aberto (ativo fora de operação)."""
    return ativo["estado_operacional"] == "fora de operação"


def acao(condicao, criticidade, alerta="sem alerta", grave=False):
    """Ação final. A tendência só pode aumentar a urgência, nunca diminuir."""
    if grave:
        return ACOES[0]
    nivel = ACOES.index(MATRIZ[(condicao, criticidade)])
    if alerta.startswith("programar manutenção"):
        nivel = min(nivel, ACOES.index("Programar manutenção"))
    elif alerta.startswith("variação alta"):
        nivel = min(nivel, ACOES.index("Inspecionar"))
    elif alerta.startswith("risco iminente"):
        nivel = max(nivel - 1, 0)
    return ACOES[nivel]


def montar(resultados):
    """Ordena os resultados de tendencia.analisar() pela regra da seção 6.4."""
    fila = []
    for r in resultados:
        at = r["ativo"]
        grave = ocorrencia_grave(at)
        fila.append(dict(r, grave=grave,
                         acao=acao(r["condicao"], at["criticidade"], r["alerta"], grave)))

    def chave(item):
        meses = item["meses_ate_50"]
        return (0 if item["grave"] else 1,                       # 1º ocorrência grave
                ACOES.index(item["acao"]),                       # 2º ação
                CRITICIDADES.index(item["ativo"]["criticidade"]),  # 3º criticidade
                meses if meses is not None else float("inf"),    # 4º quem chega antes a 50
                item["isa_atual"],                               # 5º menor ISA
                item["ativo"]["ativo_id"])                       # 6º identificador
    return sorted(fila, key=chave)


def main():
    fila = montar(t.analisar(*t.carregar()))
    print(f"{'#':>2} {'ativo':9} {'condição':9} {'crit.':6} {'ISA':>6} {'meses→50':>8}  ação")
    for i, f in enumerate(fila, 1):
        m = t.br(f["meses_ate_50"], 1) if f["meses_ate_50"] is not None else "—"
        print(f"{i:>2} {f['ativo']['ativo_id']:9} {f['condicao']:9} "
              f"{f['ativo']['criticidade']:6} {t.br(f['isa_atual'], 1):>6} {m:>8}  "
              f"{f['acao']}{' (falha em aberto)' if f['grave'] else ''}")


if __name__ == "__main__":
    main()
