"""Testes do SIGIC — apenas biblioteca padrão e asserts.
Execute a partir desta pasta:  python test_sigic.py
"""
import algoritmos as al
import modelagem as mo
import rede as rd
import simulacoes as si

rede = rd.carregar_rede()
ordem = rd.siglas(rede)

# --- dados: 10 módulos, 12 conexões, toda conexão liga módulos que existem
assert len(rede["modulos"]) == 10 and len(rede["conexoes"]) == 12
assert all(c[rd.ORIGEM] in ordem and c[rd.DESTINO] in ordem for c in rede["conexoes"])
assert all(d["status"] in rd.STATUS_VALIDOS for d in rede["estado"].values())
assert all(d["prioridade"] in rd.ORDEM_PRIORIDADE for d in rede["estado"].values())
assert abs(sum(d["consumo_kw"] for d in rede["estado"].values()) - 41.5) < 1e-9

# --- matriz: simétrica, diagonal zerada e igual à lista de adjacência
matriz = rd.montar_matriz(rede)
vizinhos = rd.montar_adjacencia(rede)
for i, a in enumerate(ordem):
    assert matriz[i][i] == 0
    for j, b in enumerate(ordem):
        assert matriz[i][j] == matriz[j][i]
        assert (matriz[i][j] > 0) == (b in vizinhos[a])

# --- BFS e DFS: alcançam todos os módulos; níveis contam os saltos
visita, nivel = al.bfs(vizinhos, "ARM")
assert sorted(visita) == sorted(ordem)
assert nivel["ARM"] == 0 and nivel["HAB"] == 1 and nivel["OXI"] == 2 and nivel["AGR"] == 3
assert sorted(al.dfs(vizinhos, "ARM")) == sorted(ordem)
assert len(al.componentes(rede)) == 1

# --- Dijkstra: pesos diferentes dando rotas diferentes
assert al.caminho_minimo(rede, "ARM", "MED") == (["ARM", "CTRL", "MED"], 290)
assert al.caminho_minimo(rede, "CTRL", "MED", "distancia") == (["CTRL", "MED"], 140)
assert al.caminho_minimo(rede, "CTRL", "MED", "tempo") == (["CTRL", "HAB", "OXI", "MED"], 6)
assert al.caminho_minimo(rede, "ARM", "ARM") == (["ARM"], 0)
# o menor caminho nunca é pior que a conexão direta, e a volta custa o mesmo que a ida
for c in rede["conexoes"]:
    assert al.caminho_minimo(rede, c[rd.ORIGEM], c[rd.DESTINO])[1] <= c[rd.DISTANCIA]
for a in ordem:
    for b in ordem:
        assert al.caminho_minimo(rede, a, b)[1] == al.caminho_minimo(rede, b, a)[1]

# --- pontos críticos
assert [(a, b) for a, b, _ in al.conexoes_criticas(rede)] == [("GER", "ARM"), ("GER", "REC"), ("CTRL", "COM")]
assert [s for s, _ in al.modulos_criticos(rede)] == ["GER", "ARM", "CTRL"]

# --- eficiência: 12 das 45 conexões possíveis
m = al.metricas(rede)
assert m["modulos"] == 10 and m["conexoes"] == 12 and m["grupos"] == 1
assert abs(m["densidade"] - 12 / 45) < 1e-9 and abs(m["grau_medio"] - 2.4) < 1e-9

# --- origem e destino sem conexão: módulo isolado fica sem rota
cortada = rd.sem_conexao(rede, "CTRL", "COM")
assert al.caminho_minimo(cortada, "ARM", "COM") == (None, al.INFINITO)
assert "COM" not in al.bfs(rd.montar_adjacencia(cortada), "ARM")[1]
assert len(al.componentes(cortada)) == 2
assert len(rede["conexoes"]) == 12                       # a rede original não foi alterada

# --- modelagem: perda cai pela metade quando a bitola dobra; quadruplica quando a carga dobra
assert abs(mo.perda_conexao(100, 10, 10) - 2 * mo.perda_conexao(100, 10, 20)) < 1e-9
assert abs(mo.perda_conexao(100, 20, 10) - 4 * mo.perda_conexao(100, 10, 10)) < 1e-9
potencia, _ = mo.fluxos(rede)
assert abs(potencia[("ARM", "HAB")] - (11.0 + 6.5 + 7.0)) < 1e-9     # HAB, OXI e AGR passam por ela
assert mo.perdas_rede(cortada)["sem_energia"] == ["COM"]
a, b = mo.coeficientes(rede)
otima = mo.secao_otima(a, b)
assert abs(mo.derivada(otima, a, b)) < 1e-9              # derivada zero no ponto crítico
assert abs(mo.derivada(16, a, b) - mo.derivada_numerica(lambda s: mo.massa(s, a, b), 16)) < 1e-4
assert abs(mo.gradiente_descendente(a, b)[0] - otima) < 1e-3
assert mo.massa(otima, a, b) < mo.massa(otima - 1, a, b) and mo.massa(otima, a, b) < mo.massa(otima + 1, a, b)
assert mo.melhor_comercial(a, b) == 35

# --- simulações
r = si.racionamento(rede, 28)
assert all(rede["estado"][s]["prioridade"] == "Crítica" for s in r["ligados"] if s != "COM")
assert r["desligados"] == ["REC", "AGR", "LAB"]
assert sum(rede["estado"][s]["consumo_kw"] for s in r["ligados"]) <= 28
assert si.racionamento(rede, 1000)["desligados"] == []
assert si.autonomia(rede, r["ligados"]) > si.autonomia(rede)
assert si.autonomia(rede, secao_mm2=35) > si.autonomia(rede)      # cabo melhor, bateria dura mais
e = si.expansao(rede, "REC", "HAB", 240, 4)
assert len(e["criticas_antes"]) == 3 and len(e["criticas_depois"]) == 1
m = si.manutencao_modulo(rede, "CTRL")
assert m["perdas_depois"]["sem_energia"] == ["COM"]
assert len(rede["conexoes"]) == 12                       # a rede original continua intacta

print("Todos os testes passaram.")
