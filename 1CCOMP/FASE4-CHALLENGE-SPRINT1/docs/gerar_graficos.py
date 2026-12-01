#!/usr/bin/env python3
"""Desenha as figuras das seções 7 e 8 a partir da base e de analise/tendencia.py.

Uso:  python3 docs/gerar_graficos.py      (requer matplotlib, só para as figuras)
Grava docs/tendencia-isa.png e docs/painel-cma.png.
"""
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import FancyBboxPatch, Rectangle

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "analise"))
sys.path.insert(0, os.path.join(AQUI, "..", "dados"))
import tendencia as t          # noqa: E402
from gerar_base import RODOVIAS  # noqa: E402

INK, INK2, GRID = "#191919", "#666666", "#e7e7e7"
AZUL, LARANJA, VERDE_AGUA = "#257de0", "#f47230", "#00b894"
STATUS = {"Normal": "#0aac23", "Atenção": "#fbb315", "Crítica": "#dc3c3d"}
SIMB = {"Normal": "●", "Atenção": "▲", "Crítica": "■"}
MARC = {"Normal": "o", "Atenção": "^", "Crítica": "s"}
MESES = t.NOMES_MES + ["dez/26", "jan/27", "fev/27", "mar/27", "abr/27", "mai/27",
                       "jun/27", "jul/27", "ago/27", "set/27"]
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10,
                     "axes.edgecolor": GRID, "axes.labelcolor": INK2,
                     "xtick.color": INK2, "ytick.color": INK2})

RES = {r["ativo"]["ativo_id"]: r for r in t.analisar(*t.carregar())}


def br(v, c=1):
    return f"{v:.{c}f}".replace(".", ",")


def faixas(ax, ymin=0):
    ax.axhspan(80, 100, color=STATUS["Normal"], alpha=0.07)
    ax.axhspan(50, 80, color=STATUS["Atenção"], alpha=0.10)
    ax.axhspan(ymin, 50, color=STATUS["Crítica"], alpha=0.07)
    for L in (80, 50):
        ax.axhline(L, color=INK2, lw=0.7, ls=":")


# ------------------------------------------------------------- figura da seção 7
def figura_tendencia():
    fig, ax = plt.subplots(figsize=(11, 5.6), dpi=150)
    faixas(ax, 30)
    fim = 17
    ax.axvline(11, color=INK2, lw=0.8)
    ax.text(11.15, 31, "nov/26 (último mês da base)", fontsize=8, color=INK2)
    ax.text(fim + 0.2, 81, "limite de Atenção (80)", fontsize=8, color=INK2)
    ax.text(fim + 0.2, 51.2, "limite Crítico (50)", fontsize=8, color=INK2)
    series = [("SAT-002", VERDE_AGUA), ("CFTV-002", LARANJA), ("CFTV-005", AZUL)]
    for nome, cor in series:
        r = RES[nome]
        g = r["reg"]
        ax.plot(r["x"], r["y"], "o", color=cor, ms=5, mec="white", zorder=3)
        ax.plot([0, 11], [g["a"], g["a"] + 11 * g["b"]], color=cor, lw=2)
        ax.plot([11, fim], [g["a"] + 11 * g["b"], g["a"] + fim * g["b"]], color=cor, lw=2,
                ls="--")
        txt = f"{nome}  b = {br(g['b'], 2)}/mês · R² = {br(g['r2'], 2)}"
        ax.text(fim + 0.2, g["a"] + fim * g["b"], txt, fontsize=8.5, color=INK, va="center")
        if r["meses_ate_50"] is not None and r["meses_ate_50"] <= fim - 11:
            tx = 11 + r["meses_ate_50"]
            ax.plot(tx, 50, "D", color=cor, ms=8, mec="white", zorder=4)
            ax.annotate(f"{nome} cruza 50\nem ~{br(r['meses_ate_50'])} meses", (tx, 50),
                        xytext=(tx - 2.2, 38), fontsize=8.5, color=INK, ha="center",
                        arrowprops=dict(arrowstyle="-", color=INK2, lw=0.8))
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.set_xlim(0, fim + 5.5)
    ax.set_ylim(30, 100)
    ax.set_xticks(range(0, fim + 1))
    ax.set_xticklabels(MESES[:fim + 1], rotation=45, ha="right", fontsize=8)
    ax.set_ylabel("ISA mensal (0–100)")
    ax.set_title("ISA mensal, reta ajustada (linha cheia) e projeção (tracejada)",
                 loc="left", color=INK, fontsize=11)
    leg = [Line2D([0], [0], color=c, lw=2, marker="o", label=n) for n, c in series]
    ax.legend(handles=leg, loc="lower left", frameon=False)
    fig.tight_layout()
    fig.savefig(os.path.join(AQUI, "tendencia-isa.png"))
    plt.close(fig)


# ------------------------------------------------------------- painel da seção 8
FILA = [  # ativo, ação de exemplo (a ação definitiva vem da seção 6)
    ("PMV-002", "priorizar atendimento"),
    ("CFTV-002", "programar manutenção"),
    ("CBX-001", "programar manutenção"),
    ("CFTV-004", "inspecionar"),
    ("SCA-002", "programar manutenção"),
    ("SAT-002", "programar manutenção"),
    ("CBX-002", "inspecionar"),
    ("PMV-003", "inspecionar"),
    ("CFTV-005", "inspecionar"),
]


def figura_painel():
    fig = plt.figure(figsize=(16, 11), dpi=150, facecolor="#f6f7f9")

    def cartao(x, y, w, h, titulo=None):
        fig.patches.append(FancyBboxPatch(
            (x, y), w, h, boxstyle="round,pad=0,rounding_size=0.006",
            transform=fig.transFigure, fc="white", ec="#dde1e6", lw=1, zorder=-5))
        if titulo:
            fig.text(x + 0.008, y + h - 0.012, titulo, fontsize=10.5, weight="bold",
                     color=INK, va="top")

    # cabeçalho e filtros
    fig.patches.append(Rectangle((0, 0.948), 1, 0.052, transform=fig.transFigure,
                                 fc=AZUL, zorder=-5))
    fig.text(0.012, 0.974, "CMA · Painel operacional", fontsize=14, weight="bold",
             color="white", va="center")
    fig.text(0.205, 0.974, "base simulada · referência nov/2026", fontsize=9,
             color="#dbe9fb", va="center")
    xf = 0.988
    for f in reversed(["Rodovia: todas ▾", "Tipo: todos ▾", "Criticidade: todas ▾",
                       "Período: dez/25 a nov/26 ▾"]):
        w = 0.0062 * len(f) + 0.012
        xf -= w
        fig.patches.append(FancyBboxPatch((xf, 0.961), w - 0.006, 0.026,
                                          boxstyle="round,pad=0,rounding_size=0.004",
                                          transform=fig.transFigure, fc="#4f97ea", ec="none"))
        fig.text(xf + (w - 0.006) / 2, 0.974, f, fontsize=8.6, color="white",
                 ha="center", va="center")

    # indicadores
    cont = {k: sum(1 for r in RES.values() if r["condicao"] == k) for k in STATUS}
    n_prog = sum(1 for r in RES.values() if r["alerta"].startswith("programar"))
    n_var = sum(1 for r in RES.values() if r["alerta"].startswith("variação"))
    kpis = [("Ativos monitorados", str(len(RES)), "2 rodovias · 5 tipos", INK),
            ("● Normal", str(cont["Normal"]), "ISA ≥ 80", STATUS["Normal"]),
            ("▲ Atenção", str(cont["Atenção"]), "50 ≤ ISA < 80", "#b07a00"),
            ("■ Crítica", str(cont["Crítica"]), "ISA < 50", STATUS["Crítica"]),
            ("Queda até 50 em ≤ 12 meses", str(n_prog), "programar manutenção", AZUL),
            ("Variação alta", str(n_var), "inspecionar", INK2)]
    wk = (0.976 - 0.008 * 5) / 6
    for i, (tt, v, sub, cor) in enumerate(kpis):
        x = 0.012 + i * (wk + 0.008)
        cartao(x, 0.845, wk, 0.09)
        fig.text(x + 0.009, 0.92, tt, fontsize=9.3, color=INK2, va="top")
        fig.text(x + 0.009, 0.868, v, fontsize=24, weight="bold", color=cor, va="center")
        fig.text(x + 0.045, 0.864, sub, fontsize=8.3, color=INK2, va="center")

    # ① tendência do ativo selecionado
    sel = RES["SAT-002"]
    g = sel["reg"]
    a = sel["ativo"]
    cartao(0.012, 0.44, 0.575, 0.395,
           f"① Tendência  ·  {a['ativo_id']} ({a['rodovia']} km {a['km']}, criticidade {a['criticidade']})")
    ax = fig.add_axes([0.045, 0.49, 0.40, 0.29])
    faixas(ax, 30)
    ax.plot(sel["x"], sel["y"], "o", color=VERDE_AGUA, ms=5, mec="white", zorder=3)
    ax.plot([0, 11], [g["a"], g["a"] + 11 * g["b"]], color=VERDE_AGUA, lw=2)
    ax.plot([11, 17], [g["a"] + 11 * g["b"], g["a"] + 17 * g["b"]], color=VERDE_AGUA, lw=2,
            ls="--")
    tx = 11 + sel["meses_ate_50"]
    ax.plot(tx, 50, "D", color=STATUS["Crítica"], ms=8, mec="white", zorder=4)
    ax.annotate(f"cruza 50 em\n~{br(sel['meses_ate_50'])} meses", (tx, 50),
                xytext=(tx - 0.5, 36), fontsize=8.3, ha="center", color=INK,
                arrowprops=dict(arrowstyle="-", color=INK2, lw=0.8))
    ax.axvline(11, color=INK2, lw=0.8)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.set_xlim(0, 17)
    ax.set_ylim(30, 100)
    ax.set_xticks(range(0, 18, 2))
    ax.set_xticklabels(MESES[0:18:2], fontsize=7.5)
    ax.tick_params(axis="y", labelsize=8)
    ax.set_ylabel("ISA", fontsize=8.5)

    xs = 0.465
    fig.text(xs, 0.79, "Regressão (12 meses)", fontsize=9, weight="bold", color=INK)
    linhas = [("ISA nov/26", f"{br(sel['isa_atual'], 2)}  ▲ Atenção"),
              ("inclinação b", f"{br(g['b'], 2)} pts/mês"),
              ("R²", f"{br(g['r2'], 2)}  (confiança {sel['confianca']})"),
              ("desvio s_e", f"{br(g['desvio'], 2)} pts"),
              ("meses até 50", f"{br(sel['meses_ate_50'])}  (~abr/27)"),
              ("alerta", "programar manutenção")]
    for i, (k, v) in enumerate(linhas):
        y = 0.765 - i * 0.022
        fig.text(xs, y, k, fontsize=8.4, color=INK2)
        fig.text(xs + 0.057, y, v, fontsize=8.4, color=AZUL if k == "alerta" else INK,
                 weight="bold" if k == "alerta" else "normal")
    fig.text(xs, 0.62, "Componentes em nov/26", fontsize=9, weight="bold", color=INK)
    c = sel["comps"][-1]
    axc = fig.add_axes([xs + 0.05, 0.465, 0.07, 0.14])
    vals = [c["D"], c["A"], c["F"], c["M"]]
    cores = [STATUS[t.condicao(v)] for v in vals]
    axc.barh(range(4), [100] * 4, color="#eef0f3", height=0.55)
    axc.barh(range(4), vals, color=cores, height=0.55)
    for i, v in enumerate(vals):
        axc.text(103, i, f"{v:.0f}", va="center", fontsize=8, color=INK)
    axc.set_yticks(range(4))
    axc.set_yticklabels(["D disponib.", "A alarmes", "F falhas", "M preventiva"],
                        fontsize=7.8, color=INK)
    axc.invert_yaxis()
    axc.set_xlim(0, 120)
    axc.set_xticks([])
    for s in axc.spines.values():
        s.set_visible(False)
    axc.tick_params(axis="y", length=0, pad=2)

    # ② comparação
    cartao(0.597, 0.44, 0.391, 0.395, "② Comparação dos ISA  ·  do pior ao melhor")
    ax2 = fig.add_axes([0.655, 0.455, 0.27, 0.34])
    ordem = sorted(RES.values(), key=lambda r: r["isa_atual"])
    for i, r in enumerate(ordem):
        ax2.barh(i, r["isa_atual"], height=0.62, color=STATUS[r["condicao"]])
        b = r["reg"]["b"]
        seta = "↓" if b <= t.INCL_MIN else "→"
        extra = " ~" if r["alerta"].startswith("variação") else ""
        ax2.text(r["isa_atual"] + 1.2, i, f"{br(r['isa_atual'])} {SIMB[r['condicao']]} {seta}{extra}",
                 va="center", fontsize=7.4, color=INK)
    ax2.set_yticks(range(len(ordem)))
    ax2.set_yticklabels([r["ativo"]["ativo_id"] for r in ordem], fontsize=7.6, color=INK)
    ax2.invert_yaxis()
    for L in (50, 80):
        ax2.axvline(L, color=INK2, lw=0.7, ls=":")
    ax2.set_xlim(0, 125)
    ax2.set_xticks([0, 50, 80, 100])
    ax2.tick_params(labelsize=7.5, length=0)
    for s in ("top", "right", "left"):
        ax2.spines[s].set_visible(False)
    fig.text(0.98, 0.79, "↓ queda ≥ 1 pt/mês   → estável   ~ variação alta",
             fontsize=7.5, color=INK2, ha="right")

    # ③ mapa
    cartao(0.012, 0.015, 0.44, 0.415, "③ Mapa dos ativos  ·  latitude e longitude da base")
    axm = fig.add_axes([0.045, 0.045, 0.30, 0.335])
    for rod, ((_, la0, lo0), (_, la1, lo1)) in RODOVIAS.items():
        axm.plot([lo0, lo1], [la0, la1], color="#c9ced6", lw=5, solid_capstyle="round", zorder=1)
    axm.text(-47.2, -22.66, "SP-348", fontsize=8.5, color=INK2)
    axm.text(-47.06, -22.87, "SP-330", fontsize=8.5, color=INK2)
    tam = {"alta": 150, "média": 80, "baixa": 40}
    rotulos = {"PMV-002": (35, 22), "CFTV-002": (40, 2), "CBX-001": (35, -18),
               "CFTV-004": (25, -6), "SAT-002": (-62, 4), "SCA-002": (-62, 2),
               "CBX-002": (-62, 4), "PMV-003": (28, 4), "CFTV-005": (25, 2)}
    for r in RES.values():
        at = r["ativo"]
        lon, lat = float(at["longitude"]), float(at["latitude"])
        axm.scatter(lon, lat, s=tam[at["criticidade"]], marker=MARC[r["condicao"]],
                    c=STATUS[r["condicao"]], edgecolors="white", linewidths=1.2, zorder=3)
        if at["ativo_id"] in rotulos:
            axm.annotate(at["ativo_id"], (lon, lat), xytext=rotulos[at["ativo_id"]],
                         textcoords="offset points", fontsize=7.3, color=INK, va="center",
                         arrowprops=dict(arrowstyle="-", color="#b5bcc5", lw=0.6), zorder=4)
    axm.set_xlim(-47.42, -46.62)
    axm.set_ylim(-23.55, -22.55)
    axm.tick_params(labelsize=7)
    axm.set_xlabel("longitude", fontsize=7.5)
    axm.set_ylabel("latitude", fontsize=7.5)
    for sp in axm.spines.values():
        sp.set_color(GRID)
    leg = [Line2D([0], [0], marker=MARC[k], color="w", markerfacecolor=STATUS[k], ms=8, label=k)
           for k in STATUS]
    leg += [Line2D([0], [0], marker="o", color="w", markerfacecolor="#9aa3ad", ms=m,
                   label=f"criticidade {k}") for k, m in (("alta", 11), ("média", 8), ("baixa", 5))]
    fig.legend(handles=leg, loc="upper left", bbox_to_anchor=(0.355, 0.375), fontsize=7.6,
               frameon=False)
    fig.text(0.358, 0.05, "Posição aproximada\n(seção 3.1).\nRótulo só nos ativos\ncom alerta ou\nfora do Normal.",
             fontsize=7.2, color=INK2)

    # ④ fila
    cartao(0.462, 0.015, 0.526, 0.415,
           "④ Fila de manutenção  ·  condição × criticidade (seção 6) + alerta de tendência")
    cab = ["#", "Ativo", "Condição", "Crit.", "Tendência", "Meses até 50", "Ação (exemplo)"]
    xc = [0.472, 0.487, 0.54, 0.605, 0.645, 0.74, 0.815]
    y = 0.385
    for ccab, x in zip(cab, xc):
        fig.text(x, y, ccab, fontsize=8.3, weight="bold", color=INK2)
    fig.lines.append(Line2D([0.47, 0.98], [y - 0.008, y - 0.008],
                            transform=fig.transFigure, color=GRID, lw=1))
    for i, (aid, acao) in enumerate(FILA):
        r = RES[aid]
        y = 0.355 - i * 0.034
        if i % 2 == 0:
            fig.patches.append(Rectangle((0.468, y - 0.012), 0.514, 0.029,
                                         transform=fig.transFigure, fc="#f6f7f9",
                                         ec="none", zorder=-4))
        b = r["reg"]["b"]
        if r["alerta"].startswith("variação"):
            tend = "variação alta"
        elif b <= t.INCL_MIN:
            tend = f"↓ {br(b, 2)}/mês"
        else:
            tend = "estável"
        m = br(r["meses_ate_50"]) if r["meses_ate_50"] is not None else "—"
        if r["condicao"] == "Crítica":
            m = "já abaixo"
        vals = [str(i + 1), aid, f"{SIMB[r['condicao']]} {r['condicao']}",
                r["ativo"]["criticidade"], tend, m, acao]
        corc = {"Crítica": STATUS["Crítica"], "Atenção": "#b07a00", "Normal": STATUS["Normal"]}
        for j, (v, x) in enumerate(zip(vals, xc)):
            fig.text(x, y, v, fontsize=8.3, va="center",
                     color=corc[r["condicao"]] if j == 2 else INK,
                     weight="bold" if j == 1 else "normal")
    fig.text(0.472, 0.028,
             "Ações e ordem são um exemplo; as definitivas vêm das regras da seção 6.\n"
             "Dentro do mesmo nível, desempata quem chega antes a 50.",
             fontsize=7.8, color=INK2, va="bottom")

    fig.savefig(os.path.join(AQUI, "painel-cma.png"), facecolor="#f6f7f9")
    plt.close(fig)


if __name__ == "__main__":
    figura_tendencia()
    figura_painel()
    print("figuras gravadas em", AQUI)
