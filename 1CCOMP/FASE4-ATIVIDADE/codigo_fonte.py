
import algoritmos as al
import rede as rd
from exemplo_grafos import REDE_EXEMPLO


def listar_modulos():
    print("\n=== LISTA DE MODULOS ===")
    for modulo in rd.siglas(REDE_EXEMPLO):
        print(f"- {modulo}")


def consultar_modulo():
    print("\n=== CONSULTA DE MODULO ===")
    sigla = input("Digite a sigla do modulo: ").upper()

    if sigla in REDE_EXEMPLO["estado"]:
        dados = REDE_EXEMPLO["estado"][sigla]
        print(f"\nModulo: {sigla}")
        print(f"Consumo: {dados['consumo_kw']} kW")
        print(f"Status: {dados['status']}")
    else:
        print("Modulo nao encontrado!")


def visualizar_conexoes():
    print("\n=== CONEXOES DA INFRAESTRUTURA ===")
    for origem, destino, distancia, tempo in REDE_EXEMPLO["conexoes"]:
        print(
            f"{origem} <-> {destino} | "
            f"Distancia: {distancia} m | Tempo: {tempo} ms"
        )


def consultar_matriz():
    print("\n=== MATRIZ DE ADJACENCIA ===")
    matriz = rd.montar_matriz(REDE_EXEMPLO)

    siglas = rd.siglas(REDE_EXEMPLO)
    print("     " + "  ".join(siglas))

    for sigla, linha in zip(siglas, matriz):
        print(f"{sigla:5}", linha)


def consultar_lista_adjacencia():
    print("\n=== LISTA DE ADJACENCIA ===")
    vizinhos = rd.montar_adjacencia(REDE_EXEMPLO)

    for modulo, conexoes in vizinhos.items():
        print(f"{modulo}: {', '.join(conexoes)}")


def buscar_modulos():
    print("\n=== BUSCA EM LARGURA (BFS) ===")
    origem = input("Digite a sigla do modulo de origem: ").upper()

    if origem not in rd.siglas(REDE_EXEMPLO):
        print("Modulo de origem nao encontrado!")
        return

    vizinhos = rd.montar_adjacencia(REDE_EXEMPLO)
    ordem, niveis = al.bfs(vizinhos, origem)

    print("\nOrdem de visitacao:")
    print(" -> ".join(ordem))

    print("\nDistancia em saltos a partir da origem:")
    for modulo, nivel in niveis.items():
        print(f"{modulo}: {nivel} salto(s)")

    print(f"\nTotal de modulos alcancados: {len(ordem)}")


def percorrer_rede():
    print("\n=== BUSCA EM PROFUNDIDADE (DFS) ===")
    origem = input("Digite a sigla do modulo de origem: ").upper()

    if origem not in rd.siglas(REDE_EXEMPLO):
        print("Modulo de origem nao encontrado!")
        return

    vizinhos = rd.montar_adjacencia(REDE_EXEMPLO)
    ordem = al.dfs(vizinhos, origem)

    print("\nOrdem de visitacao:")
    print(" -> ".join(ordem))
    print(f"\nTotal de modulos alcancados: {len(ordem)}")


def encontrar_caminho_minimo():
    print("\n=== CAMINHO MINIMO (DIJKSTRA) ===")

    origem = input("Digite o modulo de origem: ").upper()
    destino = input("Digite o modulo de destino: ").upper()

    siglas = rd.siglas(REDE_EXEMPLO)

    if origem not in siglas:
        print("Modulo de origem nao encontrado!")
        return

    if destino not in siglas:
        print("Modulo de destino nao encontrado!")
        return

    print("\nCriterio de otimizacao:")
    print("1 - Menor distancia")
    print("2 - Menor tempo")

    opcao = input("Escolha o criterio: ")

    if opcao == "1":
        peso = "distancia"
    elif opcao == "2":
        peso = "tempo"
    else:
        print("Opcao invalida!")
        return

    caminho, custo = al.caminho_minimo(
        REDE_EXEMPLO, origem, destino, peso
    )

    if caminho is None:
        print("Nao existe caminho entre os modulos.")
    else:
        print("\nCaminho encontrado:")
        print(" -> ".join(caminho))
        print(f"Custo total: {custo} {rd.UNIDADES[peso]}")


def consultar_metricas():
    print("\n=== METRICAS DA INFRAESTRUTURA ===")
    dados = al.metricas(REDE_EXEMPLO)

    print("\n=== INDICADORES GERAIS DA REDE ===")
    print(f"Quantidade de modulos: {dados['modulos']}")
    print(f"Quantidade de conexoes: {dados['conexoes']}")
    print(
        f"Densidade da rede: {dados['densidade']:.2f} "
        f"({dados['densidade'] * 100:.2f}%)"
    )
    print(f"Grau medio de conexoes: {dados['grau_medio']:.2f}")
    print(f"Media de saltos entre modulos: {dados['saltos_medios']:.2f}")
    print(f"Quantidade de componentes conectados: {dados['grupos']}")

    print("\n=== CONEXOES POR MODULO ===")
    for modulo, grau in dados["graus"].items():
        print(f"{modulo}: {grau} conexao(oes)")


def identificar_conexoes_criticas():
    print("\n=== ANALISE DE CONEXOES CRITICAS ===")

    criticas = al.conexoes_criticas(REDE_EXEMPLO)

    if not criticas:
        print("Nenhuma conexao critica identificada.")
        return

    for origem, destino, isolados in criticas:
        print(f"\nConexao critica: {origem} <-> {destino}")
        print("Modulos afetados pela remocao:", ", ".join(isolados))


def identificar_modulos_criticos():
    print("\n=== ANALISE DE MODULOS CRITICOS ===")

    criticos = al.modulos_criticos(REDE_EXEMPLO)

    if not criticos:
        print("Nenhum modulo critico identificado.")
        return

    for modulo, grupos in criticos:
        print(f"\nModulo critico: {modulo}")
        print("Grupos resultantes da indisponibilidade:")

        for indice, grupo in enumerate(grupos, start=1):
            print(f"Grupo {indice}: {', '.join(grupo)}")


def executar_sistema():
    print("\nSIGIC iniciado com sucesso!")

    while True:
        print("\n===================================")
        print("       SISTEMA SIGIC")
        print("===================================")
        print("1 - Listar modulos")
        print("2 - Consultar modulo")
        print("3 - Visualizar conexoes")
        print("4 - Consultar matriz de adjacencia")
        print("5 - Consultar lista de adjacencia")
        print("6 - Buscar modulos (BFS)")
        print("7 - Percorrer rede (DFS)")
        print("8 - Encontrar caminho minimo (Dijkstra)")
        print("9 - Consultar metricas da infraestrutura")
        print("10 - Identificar conexoes criticas")
        print("11 - Identificar modulos criticos")
        print("0 - Encerrar sistema")
        print("===================================")

        opcao = input("\nEscolha uma opcao: ")

        if opcao == "1":
            listar_modulos()
        elif opcao == "2":
            consultar_modulo()
        elif opcao == "3":
            visualizar_conexoes()
        elif opcao == "4":
            consultar_matriz()
        elif opcao == "5":
            consultar_lista_adjacencia()
        elif opcao == "6":
            buscar_modulos()
        elif opcao == "7":
            percorrer_rede()
        elif opcao == "8":
            encontrar_caminho_minimo()
        elif opcao == "9":
            consultar_metricas()
        elif opcao == "10":
            identificar_conexoes_criticas()
        elif opcao == "11":
            identificar_modulos_criticos()
        elif opcao == "0":
            print("\nSIGIC encerrado. Ate mais!")
            break
        else:
            print("\nOpcao invalida! Tente novamente.")


if __name__ == "__main__":
    executar_sistema()
