"""
Exemplo de execução dos algoritmos de grafos do SIGIC.

A rede abaixo é provisória e serve só para demonstrar e testar os algoritmos.
Ela será trocada pelos módulos e conexões definidos na infraestrutura da colônia.

Execute a partir desta pasta:  python exemplo_grafos.py
"""

import algoritmos as al
import rede as rd

SIGLAS = ["GER", "ARM", "CTRL", "HAB", "OXI", "MED", "COM", "AGR", "REC", "LAB"]

REDE_EXEMPLO = {
    "modulos": [(sigla,) for sigla in SIGLAS],
    "estado": {sigla: {"consumo_kw": 1.0, "status": "ativo"} for sigla in SIGLAS},
    # (origem, destino, distância em m, tempo em ms)
    "conexoes": [
        ("GER", "ARM", 120.0, 2.0),
        ("GER", "REC", 150.0, 4.0),
        ("ARM", "CTRL", 150.0, 2.0),
        ("ARM", "HAB", 150.0, 3.0),
        ("CTRL", "HAB", 130.0, 2.0),
        ("CTRL", "MED", 140.0, 9.0),
        ("CTRL", "COM", 140.0, 2.0),
        ("HAB", "OXI", 140.0, 2.0),
        ("OXI", "MED", 150.0, 2.0),
        ("OXI", "AGR", 140.0, 3.0),
        ("MED", "LAB", 140.0, 3.0),
        ("LAB", "AGR", 140.0, 2.0),
    ],
}


def rota(caminho):
    return " -> ".join(caminho) if caminho else "sem caminho"


def mostrar_caminho(rede, origem, destino, peso):
    caminho, custo = al.caminho_minimo(rede, origem, destino, peso)
    if caminho is None:
        print(f"  {origem} até {destino} ({peso}): sem caminho")
    else:
        print(f"  {origem} até {destino} ({peso}): {rota(caminho)}  [{custo:g} {rd.UNIDADES[peso]}]")


def main():
    rede = REDE_EXEMPLO
    vizinhos = rd.montar_adjacencia(rede)

    print("BFS a partir de ARM (módulos por número de saltos)")
    ordem, nivel = al.bfs(vizinhos, "ARM")
    for saltos in range(max(nivel.values()) + 1):
        print(f"  {saltos} salto(s): {', '.join(s for s in ordem if nivel[s] == saltos)}")

    print("\nDFS a partir de ARM (ordem de visita)")
    print("  " + ", ".join(al.dfs(vizinhos, "ARM")))

    print("\nDijkstra")
    mostrar_caminho(rede, "ARM", "MED", "distancia")
    mostrar_caminho(rede, "CTRL", "MED", "distancia")
    mostrar_caminho(rede, "CTRL", "MED", "tempo")

    print("\nConexões críticas (se falharem, isolam módulos)")
    for a, b, isolados in al.conexoes_criticas(rede):
        print(f"  {a}-{b}: isola {', '.join(isolados)}")

    print("\nMódulos críticos (se pararem, dividem a rede)")
    for sigla, grupos in al.modulos_criticos(rede):
        print(f"  {sigla}: rede dividida em {len(grupos)} grupos")

    print("\nEficiência da rede")
    m = al.metricas(rede)
    print(f"  {m['modulos']} módulos, {m['conexoes']} conexões, densidade {m['densidade']:.0%}")
    print(f"  grau médio {m['grau_medio']:.1f}, média de {m['saltos_medios']:.2f} saltos entre dois módulos")

    print("\nFalha na conexão CTRL-COM")
    cortada = rd.sem_conexao(rede, "CTRL", "COM")
    mostrar_caminho(cortada, "ARM", "COM", "distancia")
    print(f"  grupos de módulos: {len(al.componentes(cortada))}")


if __name__ == "__main__":
    main()
