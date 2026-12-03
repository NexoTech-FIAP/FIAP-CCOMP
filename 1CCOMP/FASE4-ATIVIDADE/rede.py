"""
Dados e representação da rede da colônia (grafo).

Estruturas usadas e o motivo de cada uma:
    - tupla       dados fixos de um módulo (sigla, nome) e de uma conexão;
    - lista       conjunto dos módulos e conjunto das conexões, na ordem do arquivo;
    - dicionário  dados que mudam durante a operação (consumo, status...), buscados pela sigla;
    - matriz      pesos entre cada par de módulos (matriz de adjacência), usada no Dijkstra.
"""

import csv
from pathlib import Path

PASTA_DADOS = Path(__file__).resolve().parent / "arquivos_auxiliares"

# Posição de cada campo dentro das tuplas, para não espalhar números soltos pelo código.
SIGLA, NOME = 0, 1                                         # tupla de módulo
ORIGEM, DESTINO, DISTANCIA, TEMPO = 0, 1, 2, 3             # tupla de conexão

# Pesos que uma conexão pode ter: distância do cabo (energia) ou tempo de transmissão (dados).
PESOS = {"distancia": DISTANCIA, "tempo": TEMPO}
UNIDADES = {"distancia": "m", "tempo": "ms"}

STATUS_VALIDOS = ("ativo", "alerta", "manutencao")
# Ordem de atendimento no racionamento: quanto menor o número, mais importante o módulo.
ORDEM_PRIORIDADE = {"Crítica": 1, "Alta": 2, "Média": 3}


def carregar_rede(pasta=PASTA_DADOS):
    """Lê os dois arquivos CSV e devolve a rede como um dicionário com três partes."""
    modulos = []   # lista de tuplas: dados fixos
    estado = {}    # dicionário sigla -> dados operacionais
    with open(Path(pasta) / "modulos.csv", encoding="utf-8", newline="") as arquivo:
        for linha in csv.DictReader(arquivo):
            sigla = linha["sigla"]
            modulos.append((sigla, linha["nome"]))
            estado[sigla] = {
                "consumo_kw": float(linha["consumo_kw"]),
                "prioridade": linha["prioridade"],            # Crítica, Alta ou Média
                "capacidade": linha["capacidade"],            # capacidade principal, em texto
                "mensagens_h": int(linha["mensagens_h"]),
                "status": linha["status"],
            }

    conexoes = []  # lista de tuplas (origem, destino, distância em m, tempo em ms)
    with open(Path(pasta) / "conexoes.csv", encoding="utf-8", newline="") as arquivo:
        for linha in csv.DictReader(arquivo):
            conexoes.append((linha["origem"], linha["destino"],
                             float(linha["distancia_m"]), float(linha["tempo_ms"])))

    return {"modulos": modulos, "estado": estado, "conexoes": conexoes}


def siglas(rede):
    """Lista das siglas, na mesma ordem das linhas e colunas da matriz."""
    return [modulo[SIGLA] for modulo in rede["modulos"]]


def buscar_modulo(rede, sigla):
    """Devolve a tupla do módulo com essa sigla, ou None se não existir."""
    for modulo in rede["modulos"]:
        if modulo[SIGLA] == sigla:
            return modulo
    return None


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


# --- Cópias modificadas da rede, usadas nas simulações (a rede original não é alterada) ---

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


def com_conexao(rede, a, b, distancia_m, tempo_ms):
    """Cópia da rede com uma conexão nova entre a e b (simula uma expansão)."""
    nova = copiar_rede(rede)
    nova["conexoes"].append((a, b, float(distancia_m), float(tempo_ms)))
    return nova
