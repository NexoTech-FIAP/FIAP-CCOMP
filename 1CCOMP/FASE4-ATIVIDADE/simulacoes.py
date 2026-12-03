"""
Simulações de situações operacionais da colônia.

Cada função monta uma cópia modificada da rede, roda os algoritmos de novo e devolve
o resultado para comparação. A rede original nunca é alterada.
"""

import algoritmos as al
import modelagem as mo
import rede as rd


def comparar_rotas(antes, depois, fonte=mo.FONTE):
    """Rota de energia de cada módulo antes e depois de uma mudança na rede.

    Devolve uma lista de tuplas (sigla, distância antes, distância depois, caminho depois).
    """
    custos_antes, _ = al.dijkstra(antes, fonte)
    custos_depois, anteriores = al.dijkstra(depois, fonte)
    linhas = []
    for sigla in rd.siglas(antes):
        if sigla == fonte or depois["estado"][sigla]["status"] == "manutencao":
            continue
        if custos_depois[sigla] == al.INFINITO:
            caminho = None
        else:
            caminho = al.reconstruir_caminho(anteriores, sigla)
        linhas.append((sigla, custos_antes[sigla], custos_depois[sigla], caminho))
    return linhas


def falha_conexao(rede, a, b):
    """Um cabo se rompe: quem fica sem energia e quais rotas ficam mais longas?"""
    depois = rd.sem_conexao(rede, a, b)
    return {
        "rede": depois,
        "rotas": comparar_rotas(rede, depois),
        "perdas_antes": mo.perdas_rede(rede),
        "perdas_depois": mo.perdas_rede(depois),
    }


def manutencao_modulo(rede, sigla):
    """Um módulo entra em manutenção e deixa de repassar energia para os vizinhos."""
    depois = rd.sem_modulo(rede, sigla)
    return {
        "rede": depois,
        "rotas": comparar_rotas(rede, depois),
        "perdas_antes": mo.perdas_rede(rede),
        "perdas_depois": mo.perdas_rede(depois),
    }


def racionamento(rede, disponivel_kw):
    """Energia limitada (tempestade de poeira, por exemplo): quem continua ligado?

    Os módulos são atendidos por ordem de prioridade (Crítica, Alta, Média). Dentro da mesma
    prioridade, o de menor consumo vem antes, para manter o maior número de módulos ligado.
    """
    fila = sorted(rd.siglas(rede),
                  key=lambda s: (rd.ORDEM_PRIORIDADE[rede["estado"][s]["prioridade"]],
                                 rede["estado"][s]["consumo_kw"]))
    ligados, desligados = [], []
    sobra = disponivel_kw
    for sigla in fila:
        consumo = rede["estado"][sigla]["consumo_kw"]
        if consumo <= sobra + 1e-9:                # folga para o arredondamento de decimais
            ligados.append(sigla)
            sobra -= consumo
        else:
            desligados.append(sigla)
    return {"ligados": ligados, "desligados": desligados, "sobra_kw": sobra}


def autonomia(rede, ligados=None, secao_mm2=mo.SECAO_ATUAL):
    """Horas que a bateria central aguenta sem geração, contando as perdas nos cabos."""
    teste = rd.copiar_rede(rede)
    if ligados is not None:
        for sigla in rd.siglas(teste):
            if sigla not in ligados:
                teste["estado"][sigla]["consumo_kw"] = 0.0     # módulo desligado não consome
    perdas = mo.perdas_rede(teste, secao_mm2)
    carga = perdas["entregue_kw"] + perdas["perdida_kw"] + teste["estado"][mo.FONTE]["consumo_kw"]
    return mo.CAPACIDADE_BATERIA_KWH / carga if carga else float("inf")


def expansao(rede, a, b, distancia_m, tempo_ms):
    """Instala uma conexão nova e mede se a rede ficou menos vulnerável."""
    depois = rd.com_conexao(rede, a, b, distancia_m, tempo_ms)
    return {
        "rede": depois,
        "criticas_antes": al.conexoes_criticas(rede),
        "criticas_depois": al.conexoes_criticas(depois),
        "perdas_antes": mo.perdas_rede(rede),
        "perdas_depois": mo.perdas_rede(depois),
    }
