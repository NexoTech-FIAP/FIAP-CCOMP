"""
Algoritmos de grafos do SIGIC: BFS, DFS, Dijkstra e as análises feitas com eles.
"""

import rede as rd

INFINITO = float("inf")


def bfs(vizinhos, origem):
    """Busca em largura: visita a rede em camadas a partir da origem.

    Devolve a ordem de visita e o nível de cada módulo, que é o número de conexões
    (saltos) entre ele e a origem. Quem não aparece no dicionário não foi alcançado.
    """
    nivel = {origem: 0}
    ordem = []
    fila = [origem]
    while fila:
        atual = fila.pop(0)          # o primeiro que entrou é o primeiro que sai
        ordem.append(atual)
        for vizinho in vizinhos[atual]:
            if vizinho not in nivel:
                nivel[vizinho] = nivel[atual] + 1
                fila.append(vizinho)
    return ordem, nivel


def dfs(vizinhos, origem, visitados=None):
    """Busca em profundidade: segue um caminho até o fim antes de voltar e tentar outro."""
    if visitados is None:
        visitados = []
    visitados.append(origem)
    for vizinho in vizinhos[origem]:
        if vizinho not in visitados:
            dfs(vizinhos, vizinho, visitados)
    return visitados


def componentes(rede):
    """Separa a rede em grupos de módulos ligados entre si, usando a DFS.

    Uma rede saudável tem um grupo só. Mais de um grupo significa que há módulos isolados.
    """
    vizinhos = rd.montar_adjacencia(rede)
    grupos = []
    ja_vistos = []
    for sigla in rd.siglas(rede):
        if sigla not in ja_vistos:
            grupo = dfs(vizinhos, sigla)
            grupos.append(grupo)
            ja_vistos.extend(grupo)
    return grupos


def dijkstra(rede, origem, peso="distancia"):
    """Menor custo da origem até cada módulo, pela matriz de adjacência.

    A cada rodada o algoritmo escolhe o módulo ainda aberto com o menor custo conhecido,
    fecha esse módulo e tenta melhorar o custo dos vizinhos passando por ele.
    Devolve dois dicionários: o custo até cada módulo e o módulo anterior no melhor caminho.
    """
    ordem = rd.siglas(rede)
    matriz = rd.montar_matriz(rede, peso)
    total = len(ordem)

    custo = [INFINITO] * total
    anterior = [None] * total
    fechado = [False] * total
    custo[ordem.index(origem)] = 0

    for _ in range(total):
        # escolhe o módulo aberto mais próximo da origem
        atual = None
        for i in range(total):
            if not fechado[i] and (atual is None or custo[i] < custo[atual]):
                atual = i
        if atual is None or custo[atual] == INFINITO:
            break                     # o que sobrou não tem ligação com a origem
        fechado[atual] = True

        # relaxamento: o caminho passando por "atual" é melhor que o já conhecido?
        for vizinho in range(total):
            peso_conexao = matriz[atual][vizinho]
            if peso_conexao > 0 and not fechado[vizinho]:
                novo = custo[atual] + peso_conexao
                if novo < custo[vizinho]:
                    custo[vizinho] = novo
                    anterior[vizinho] = atual

    custos = {ordem[i]: custo[i] for i in range(total)}
    anteriores = {ordem[i]: (ordem[anterior[i]] if anterior[i] is not None else None)
                  for i in range(total)}
    return custos, anteriores


def reconstruir_caminho(anteriores, destino):
    """Volta do destino até a origem pelos anteriores e devolve o caminho na ordem certa."""
    caminho = [destino]
    while anteriores[caminho[-1]] is not None:
        caminho.append(anteriores[caminho[-1]])
    caminho.reverse()
    return caminho


def caminho_minimo(rede, origem, destino, peso="distancia"):
    """Melhor rota entre dois módulos. Devolve (caminho, custo) ou (None, infinito)."""
    custos, anteriores = dijkstra(rede, origem, peso)
    if custos[destino] == INFINITO:
        return None, INFINITO
    return reconstruir_caminho(anteriores, destino), custos[destino]


def conexoes_criticas(rede):
    """Conexões que, se falharem, deixam algum módulo isolado (pontes do grafo).

    Para cada conexão: retira, roda a BFS e confere se todos os módulos ainda são alcançados.
    """
    total = len(rede["modulos"])
    inicio = rd.siglas(rede)[0]
    criticas = []
    for conexao in rede["conexoes"]:
        a, b = conexao[rd.ORIGEM], conexao[rd.DESTINO]
        teste = rd.sem_conexao(rede, a, b)
        alcancados, _ = bfs(rd.montar_adjacencia(teste), inicio)
        if len(alcancados) < total:
            isolados = [s for s in rd.siglas(rede) if s not in alcancados]
            # guarda o lado menor, que é o grupo que fica sem ligação com o resto
            if len(isolados) > total / 2:
                isolados = alcancados
            criticas.append((a, b, isolados))
    return criticas


def modulos_criticos(rede):
    """Módulos que, se pararem, separam os outros em grupos (pontos de articulação)."""
    criticos = []
    for sigla in rd.siglas(rede):
        teste = rd.sem_modulo(rede, sigla)
        grupos = [g for g in componentes(teste) if g != [sigla]]
        if len(grupos) > 1:
            criticos.append((sigla, grupos))
    return criticos


def metricas(rede):
    """Números que resumem a rede: tamanho, densidade, graus e distância média em saltos."""
    vizinhos = rd.montar_adjacencia(rede)
    n = len(rede["modulos"])
    m = len(rede["conexoes"])
    graus = {sigla: len(lista) for sigla, lista in vizinhos.items()}

    # média de saltos entre todos os pares alcançáveis, com uma BFS por módulo
    soma_saltos, pares = 0, 0
    for sigla in vizinhos:
        _, nivel = bfs(vizinhos, sigla)
        soma_saltos += sum(nivel.values())
        pares += len(nivel) - 1

    return {
        "modulos": n,
        "conexoes": m,
        "densidade": 2 * m / (n * (n - 1)),        # conexões existentes / conexões possíveis
        "grau_medio": 2 * m / n,
        "graus": graus,
        "saltos_medios": soma_saltos / pares if pares else 0,
        "grupos": len(componentes(rede)),
    }
