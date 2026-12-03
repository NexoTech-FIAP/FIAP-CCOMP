"""
Representação da rede da colônia como grafo, usada pelos algoritmos.

A rede é um dicionário com três partes:
    - "modulos"   lista de tuplas com os dados fixos de cada módulo (a sigla vem primeiro);
    - "estado"    dicionário sigla -> dados que mudam durante a operação (consumo, status...);
    - "conexoes"  lista de tuplas (origem, destino, distância em m, tempo em ms).

A leitura dos dados da colônia entra junto com a definição da infraestrutura.
"""

# Posição de cada campo dentro das tuplas, para não espalhar números soltos pelo código.
SIGLA = 0                                                  # tupla de módulo
ORIGEM, DESTINO, DISTANCIA, TEMPO = 0, 1, 2, 3             # tupla de conexão

# Pesos que uma conexão pode ter: distância do cabo (energia) ou tempo de transmissão (dados).
PESOS = {"distancia": DISTANCIA, "tempo": TEMPO}
UNIDADES = {"distancia": "m", "tempo": "ms"}


def siglas(rede):
    """Lista das siglas, na mesma ordem das linhas e colunas da matriz."""
    return [modulo[SIGLA] for modulo in rede["modulos"]]


def montar_matriz(rede, peso="distancia"):
    """Matriz de adjacência: matriz[i][j] é o peso da conexão entre os módulos i e j.

    O valor 0 significa que não há conexão direta. Como energia e dados circulam nos dois
    sentidos, o grafo é não direcionado e a matriz fica simétrica.
    """
    ordem = siglas(rede)
    posicao = {sigla: i for i, sigla in enumerate(ordem)}
    matriz = [[0] * len(ordem) for _ in ordem]
    campo = PESOS[peso]
    for conexao in rede["conexoes"]:
        i, j = posicao[conexao[ORIGEM]], posicao[conexao[DESTINO]]
        matriz[i][j] = conexao[campo]
        matriz[j][i] = conexao[campo]
    return matriz


def montar_adjacencia(rede):
    """Lista de adjacência: dicionário sigla -> lista com as siglas dos vizinhos."""
    vizinhos = {sigla: [] for sigla in siglas(rede)}
    for conexao in rede["conexoes"]:
        vizinhos[conexao[ORIGEM]].append(conexao[DESTINO])
        vizinhos[conexao[DESTINO]].append(conexao[ORIGEM])
    return vizinhos


# --- Cópias modificadas da rede, usadas para testar falhas (a rede original não é alterada) ---

def copiar_rede(rede):
    return {
        "modulos": list(rede["modulos"]),
        "estado": {sigla: dict(dados) for sigla, dados in rede["estado"].items()},
        "conexoes": list(rede["conexoes"]),
    }


def mesma_conexao(conexao, a, b):
    """A conexão liga a e b? A ordem não importa, porque o grafo é não direcionado."""
    return {conexao[ORIGEM], conexao[DESTINO]} == {a, b}


def sem_conexao(rede, a, b):
    """Cópia da rede sem a conexão entre a e b (simula um cabo rompido)."""
    nova = copiar_rede(rede)
    nova["conexoes"] = [c for c in rede["conexoes"] if not mesma_conexao(c, a, b)]
    return nova


def sem_modulo(rede, sigla):
    """Cópia da rede com o módulo em manutenção: ele para de consumir e de repassar energia."""
    nova = copiar_rede(rede)
    nova["conexoes"] = [c for c in rede["conexoes"] if sigla not in (c[ORIGEM], c[DESTINO])]
    nova["estado"][sigla]["status"] = "manutencao"
    nova["estado"][sigla]["consumo_kw"] = 0.0
    return nova
