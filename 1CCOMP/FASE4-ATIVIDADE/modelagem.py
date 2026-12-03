"""
Modelagem matemática do SIGIC: perda de energia nos cabos e escolha da melhor bitola.

Fenômeno modelado
    Todo cabo tem resistência, então parte da energia vira calor no caminho (efeito Joule).
    Cabo mais grosso perde menos, mas pesa mais, e cada quilo levado a Marte custa caro.

Fórmulas
    R = 2 * RHO * d / s                 resistência da conexão (ohm); o 2 conta ida e volta
    I = P / V                           corrente (A) para entregar a potência P na tensão V
    perda = R * I²                      potência perdida na conexão (W)

    M(s) = a / s + b * s                massa total trazida da Terra (kg), em função da bitola s
        a / s   massa de painéis e baterias extras para repor a energia perdida
        b * s   massa dos próprios cabos

Otimização
    M'(s) = -a / s² + b                 derivada: quanto a massa muda ao engrossar o cabo
    M'(s) = 0  ->  s* = raiz(a / b)     ponto crítico
    M''(s) = 2a / s³ > 0                derivada segunda positiva: o ponto crítico é um mínimo
"""

import algoritmos as al
import rede as rd

FONTE = "ARM"                  # a energia sai do Armazenamento para os demais módulos

# Parâmetros físicos
RHO = 0.0282                   # resistividade do alumínio, em ohm.mm²/m
DENSIDADE = 0.0027             # massa do alumínio, em kg por metro para cada mm² de bitola
TENSAO = 400.0                 # tensão do barramento de distribuição, em volts

CAPACIDADE_BATERIA_KWH = 240.0   # energia guardada no Armazenamento (definição da rede)

# Decisões de projeto da equipe (premissas, não valores medidos)
SECAO_ATUAL = 16.0             # bitola dos cabos instalados hoje, em mm²
KG_POR_KW = 150.0              # kg de painéis e baterias para fornecer 1 kW o tempo todo
SECOES_COMERCIAIS = [10, 16, 25, 35, 50, 70, 95]   # bitolas padronizadas, em mm²


def fluxos(rede, fonte=FONTE):
    """Potência (kW) que passa em cada conexão para abastecer todos os módulos.

    Cada módulo recebe energia pelo menor caminho desde a fonte (Dijkstra por distância).
    A potência dele é somada em todas as conexões desse caminho, por isso as conexões
    mais próximas da fonte carregam mais.
    Devolve (dicionário conexão -> kW, lista de módulos que ficaram sem energia).
    """
    custos, anteriores = al.dijkstra(rede, fonte, "distancia")
    potencia = {(c[rd.ORIGEM], c[rd.DESTINO]): 0.0 for c in rede["conexoes"]}
    sem_energia = []

    for sigla in rd.siglas(rede):
        consumo = rede["estado"][sigla]["consumo_kw"]
        if sigla == fonte or consumo == 0:
            continue
        if custos[sigla] == al.INFINITO:
            sem_energia.append(sigla)
            continue
        caminho = al.reconstruir_caminho(anteriores, sigla)
        for a, b in zip(caminho, caminho[1:]):       # pares de módulos vizinhos no caminho
            chave = (a, b) if (a, b) in potencia else (b, a)
            potencia[chave] += consumo
    return potencia, sem_energia


def perda_conexao(distancia_m, potencia_kw, secao_mm2):
    """Potência perdida (kW) em uma conexão: R * I²."""
    resistencia = 2 * RHO * distancia_m / secao_mm2
    corrente = potencia_kw * 1000 / TENSAO
    return resistencia * corrente ** 2 / 1000


def perdas_rede(rede, secao_mm2=SECAO_ATUAL, fonte=FONTE):
    """Perda em cada conexão e eficiência da distribuição com a bitola informada."""
    potencia, sem_energia = fluxos(rede, fonte)
    por_conexao = []
    for conexao in rede["conexoes"]:
        chave = (conexao[rd.ORIGEM], conexao[rd.DESTINO])
        perda = perda_conexao(conexao[rd.DISTANCIA], potencia[chave], secao_mm2)
        por_conexao.append((chave[0], chave[1], potencia[chave], perda))

    entregue = sum(rede["estado"][s]["consumo_kw"] for s in rd.siglas(rede)
                   if s != fonte and s not in sem_energia)
    perdida = sum(item[3] for item in por_conexao)
    return {
        "por_conexao": por_conexao,
        "entregue_kw": entregue,
        "perdida_kw": perdida,
        "eficiencia": entregue / (entregue + perdida) if entregue else 0.0,
        "sem_energia": sem_energia,
    }


def coeficientes(rede, fonte=FONTE):
    """Calcula a e b de M(s) = a/s + b*s a partir da rede atual."""
    perda_com_1mm2 = perdas_rede(rede, 1.0, fonte)["perdida_kw"]     # perda = (isso) / s
    comprimento = sum(c[rd.DISTANCIA] for c in rede["conexoes"])
    a = KG_POR_KW * perda_com_1mm2
    b = DENSIDADE * 2 * comprimento                                  # 2: ida e volta
    return a, b


def massa(s, a, b):
    """M(s): massa total trazida da Terra, em kg."""
    return a / s + b * s


def derivada(s, a, b):
    """M'(s), pela regra da potência: (a * s^-1)' = -a * s^-2 e (b * s)' = b."""
    return -a / s ** 2 + b


def derivada_numerica(funcao, x, h=1e-4):
    """Aproxima a derivada pela inclinação entre dois pontos bem próximos de x."""
    return (funcao(x + h) - funcao(x - h)) / (2 * h)


def secao_otima(a, b):
    """Solução exata de M'(s) = 0."""
    return (a / b) ** 0.5


def gradiente_descendente(a, b, inicio=SECAO_ATUAL, taxa=0.5, limite=10000, tolerancia=1e-6):
    """Procura o mínimo de M(s) andando sempre contra a inclinação.

    Se a derivada é negativa, engrossar o cabo reduz a massa, então s aumenta.
    Se é positiva, s diminui. Para quando a inclinação fica praticamente zero.
    Devolve (bitola encontrada, número de passos).
    """
    s = inicio
    for passo in range(1, limite + 1):
        inclinacao = derivada_numerica(lambda x: massa(x, a, b), s)
        if abs(inclinacao) < tolerancia:
            return s, passo
        s = max(s - taxa * inclinacao, 0.5)      # a bitola nunca pode zerar nem ficar negativa
    return s, limite


def melhor_comercial(a, b):
    """Entre as bitolas vendidas, a que dá a menor massa total."""
    return min(SECOES_COMERCIAIS, key=lambda s: massa(s, a, b))
