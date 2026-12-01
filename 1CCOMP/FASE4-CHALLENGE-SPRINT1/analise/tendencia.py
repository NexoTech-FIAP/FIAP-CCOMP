#!/usr/bin/env python3
"""Tendência do índice de saúde (ISA) por regressão linear simples (opção 3B).

Uso:  python3 analise/tendencia.py

Lê dados/historico.csv e dados/ativos.csv, calcula o ISA de cada equipamento em
cada mês, ajusta uma reta aos 12 meses e aplica as regras da seção 7 do README.
Grava analise/tendencia.csv e mostra o resultado na tela.

Só usa a biblioteca padrão. A regressão é feita pela fórmula, sem biblioteca
pronta, para que cada passo da conta possa ser conferido.
"""
import csv
import os

PASTA = os.path.dirname(os.path.abspath(__file__))
DADOS = os.path.join(PASTA, "..", "dados")

# ---------------------------------------------------------------- índice (seção 4)
PESOS = {"D": 0.40, "A": 0.25, "F": 0.20, "M": 0.15}
LIM_ALARMES, LIM_FALHAS, LIM_ATRASO = 10, 5, 30
PERIODICIDADE_PREVENTIVA = 182       # dias (preventiva semestral, seção 3.4)

# ---------------------------------------------------------------- regras (seção 7)
LIMIAR_ATENCAO = 80
LIMIAR_CRITICO = 50
MIN_MESES = 6
DESVIO_MAX = 7.0          # pontos de ISA: acima disso a série varia demais para uma reta
INCL_MIN = -1.0           # pontos/mês: queda menor que isso é tratada como ruído
INCL_ACELERADA = -3.0     # pontos/mês
R2_MIN = 0.30             # abaixo disso a queda não tem padrão claro
R2_ALTA = 0.50
MESES_IMINENTE = 3        # cruza 50 em até 3 meses: risco iminente
MESES_PROGRAMAR = 12      # cruza 50 em até 12 meses: programar manutenção

NOMES_MES = ["dez/25", "jan/26", "fev/26", "mar/26", "abr/26", "mai/26",
             "jun/26", "jul/26", "ago/26", "set/26", "out/26", "nov/26"]


def componentes(linha):
    """Notas D, A, F e M (0 a 100) de um mês do histórico."""
    atraso = max(0, int(linha["dias_desde_preventiva"]) - PERIODICIDADE_PREVENTIVA)
    return {
        "D": float(linha["disponibilidade_pct"]),
        "A": 100 * (1 - min(int(linha["alarmes"]) / LIM_ALARMES, 1)),
        "F": 100 * (1 - min(int(linha["falhas"]) / LIM_FALHAS, 1)),
        "M": 100 * (1 - min(atraso / LIM_ATRASO, 1)),
    }


def calcular_isa(c):
    return sum(PESOS[k] * c[k] for k in PESOS)


def condicao(isa):
    if isa >= LIMIAR_ATENCAO:
        return "Normal"
    if isa >= LIMIAR_CRITICO:
        return "Atenção"
    return "Crítica"


def regressao(x, y):
    """Mínimos quadrados. Devolve a, b, R² e o desvio dos resíduos."""
    n = len(x)
    xm, ym = sum(x) / n, sum(y) / n
    sxy = sum((xi - xm) * (yi - ym) for xi, yi in zip(x, y))
    sxx = sum((xi - xm) ** 2 for xi in x)
    b = sxy / sxx
    a = ym - b * xm
    ss_res = sum((yi - (a + b * xi)) ** 2 for xi, yi in zip(x, y))
    ss_tot = sum((yi - ym) ** 2 for yi in y)
    r2 = 1 - ss_res / ss_tot if ss_tot else 1.0
    desvio = (ss_res / (n - 2)) ** 0.5
    return {"a": a, "b": b, "r2": r2, "desvio": desvio, "xm": xm, "ym": ym,
            "sxy": sxy, "sxx": sxx}


def meses_ate(limiar, a, b, x_atual):
    """Meses, a partir do mês atual, até a reta cruzar o limiar (None se não cai)."""
    if b >= 0:
        return None
    return (limiar - a) / b - x_atual


def diagnosticar(isa_atual, reg, n):
    """Aplica as regras na ordem da seção 7.3. Devolve (tendência, confiança, meses, alerta)."""
    b = reg["b"]
    if n < MIN_MESES:
        return "—", "—", None, "sem previsão (poucos meses)"
    if isa_atual < LIMIAR_CRITICO:
        return tendencia(b), "—", None, "já crítica: regra da seção 6"
    if reg["desvio"] > DESVIO_MAX:
        return "variação alta", "—", None, "variação alta: inspecionar"
    if b > INCL_MIN:
        return "estável", "—", None, "sem alerta"
    if reg["r2"] < R2_MIN:
        return tendencia(b), "baixa", None, "queda sem padrão claro: acompanhar"
    conf = "alta" if reg["r2"] >= R2_ALTA else "média"
    m = meses_ate(LIMIAR_CRITICO, reg["a"], b, n - 1)
    if m <= MESES_IMINENTE:
        alerta = "risco iminente: sobe um nível"
    elif m <= MESES_PROGRAMAR:
        alerta = "programar manutenção antes do limite"
    else:
        alerta = "acompanhar"
    return tendencia(b), conf, m, alerta


def tendencia(b):
    if b <= INCL_ACELERADA:
        return "degradação acelerada"
    if b <= INCL_MIN:
        return "degradação lenta"
    return "estável"


def carregar():
    with open(os.path.join(DADOS, "ativos.csv"), encoding="utf-8") as f:
        ativos = list(csv.DictReader(f))
    with open(os.path.join(DADOS, "historico.csv"), encoding="utf-8") as f:
        historico = list(csv.DictReader(f))
    return ativos, historico


def analisar(ativos, historico):
    resultados = []
    for at in ativos:
        meses = [h for h in historico if h["ativo_id"] == at["ativo_id"]]
        meses.sort(key=lambda h: h["mes"])
        comps = [componentes(h) for h in meses]
        y = [calcular_isa(c) for c in comps]
        x = list(range(len(y)))
        reg = regressao(x, y)
        tend, conf, m50, alerta = diagnosticar(y[-1], reg, len(y))
        resultados.append({
            "ativo": at, "x": x, "y": y, "comps": comps, "reg": reg,
            "isa_atual": y[-1], "condicao": condicao(y[-1]), "tendencia": tend,
            "confianca": conf, "meses_ate_50": m50, "alerta": alerta,
        })
    return resultados


def br(v, casas=2):
    return f"{v:.{casas}f}".replace(".", ",")


def main():
    ativos, historico = carregar()
    res = analisar(ativos, historico)

    print(f"{'ativo':9} {'cenário':11} {'crit.':6} {'ISA nov':>7} {'condição':9} "
          f"{'b':>6} {'R²':>5} {'s_e':>5} {'meses→50':>8}  alerta")
    for r in res:
        a, g = r["ativo"], r["reg"]
        m = br(r["meses_ate_50"], 1) if r["meses_ate_50"] is not None else "—"
        print(f"{a['ativo_id']:9} {a['cenario_simulado']:11} {a['criticidade']:6} "
              f"{br(r['isa_atual'], 1):>7} {r['condicao']:9} {br(g['b']):>6} "
              f"{br(g['r2']):>5} {br(g['desvio'], 1):>5} {m:>8}  {r['alerta']}")

    with open(os.path.join(PASTA, "tendencia.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["ativo_id", "isa_nov", "condicao", "a", "b", "r2", "desvio",
                    "tendencia", "confianca", "meses_ate_50", "alerta"])
        for r in res:
            g = r["reg"]
            w.writerow([r["ativo"]["ativo_id"], round(r["isa_atual"], 2), r["condicao"],
                        round(g["a"], 2), round(g["b"], 2), round(g["r2"], 2),
                        round(g["desvio"], 2), r["tendencia"], r["confianca"],
                        "" if r["meses_ate_50"] is None else round(r["meses_ate_50"], 1),
                        r["alerta"]])

    # Conta detalhada do exemplo da seção 7.4
    ex = next(r for r in res if r["ativo"]["ativo_id"] == "SAT-002")
    g = ex["reg"]
    print("\nSAT-002 – ISA mensal:", " ".join(br(v) for v in ex["y"]))
    print(f"x̄={br(g['xm'])}  ȳ={br(g['ym'])}  Sxy={br(g['sxy'])}  Sxx={br(g['sxx'])}  "
          f"b={br(g['b'])}  a={br(g['a'])}  R²={br(g['r2'])}  s_e={br(g['desvio'])}  "
          f"t50={br((50 - g['a']) / g['b'])}")


if __name__ == "__main__":
    main()
