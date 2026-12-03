"""Testes dos algoritmos de grafos — apenas biblioteca padrão e asserts.
Execute a partir desta pasta:  python test_grafos.py
"""
import algoritmos as al
import rede as rd
from exemplo_grafos import REDE_EXEMPLO as rede

ordem = rd.siglas(rede)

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

print("Todos os testes passaram.")
