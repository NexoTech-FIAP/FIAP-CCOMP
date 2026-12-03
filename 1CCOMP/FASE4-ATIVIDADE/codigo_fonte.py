"""
SIGIC - Sistema Inteligente de Gerenciamento da Infraestrutura da Colônia.

Programa principal: mostra o menu no terminal e chama as funções dos outros arquivos.
    rede.py        leitura dos dados e representação da rede (lista e matriz de adjacência)
    algoritmos.py  BFS, DFS, Dijkstra, pontos críticos e métricas
    modelagem.py   perda de energia nos cabos e escolha da melhor bitola
    simulacoes.py  falhas, manutenção, racionamento e expansão

Execute a partir desta pasta:  python codigo_fonte.py
"""

import algoritmos as al
import modelagem as mo
import rede as rd
import simulacoes as si

# A rede é lida uma única vez dos arquivos CSV da pasta arquivos_auxiliares.
REDE = rd.carregar_rede()

NOITE_MARCIANA_H = 12      # duração aproximada da noite em Marte, sem geração solar


# ----------------------------------------------------------------------------
# Funções de apoio: leitura de dados digitados e formatação
# ----------------------------------------------------------------------------

def nome(sigla):
    """Nome completo do módulo, para o usuário não precisar decorar as siglas."""
    return rd.buscar_modulo(REDE, sigla)[rd.NOME]


def ler_modulo(mensagem):
    """Pede uma sigla e devolve em maiúsculas; devolve None se o módulo não existir."""
    sigla = input(mensagem).strip().upper()
    if sigla not in REDE["estado"]:
        print(f"Módulo não encontrado! Siglas válidas: {', '.join(rd.siglas(REDE))}")
        return None
    return sigla


def ler_numero(mensagem):
    """Pede um número positivo (aceita vírgula ou ponto); devolve None se for inválido."""
    texto = input(mensagem).strip().replace(",", ".")
    try:
        valor = float(texto)
    except ValueError:
        valor = 0
    if valor <= 0:
        print("Valor inválido! Digite um número maior que zero.")
        return None
    return valor


def mostrar_perdas(perdas):
    """Resumo da distribuição de energia: quanto chega, quanto se perde e quem ficou sem."""
    print(f"  Entregue aos módulos: {perdas['entregue_kw']:5.1f} kW")
    print(f"  Perdido nos cabos:    {perdas['perdida_kw']:5.2f} kW")
    print(f"  Eficiência:           {perdas['eficiencia']:6.1%}")
    if perdas["sem_energia"]:
        print(f"  SEM ENERGIA:          {', '.join(perdas['sem_energia'])}")


def mostrar_rotas(rotas):
    """Compara a rota de energia de cada módulo antes e depois de uma mudança na rede."""
    print(f"  {'Módulo':7s}{'Antes':>8s}{'Depois':>9s}  Nova rota de energia")
    mudou = False
    for sigla, antes, depois, caminho in rotas:
        if caminho is None:
            print(f"  {sigla:7s}{antes:6.0f} m{'---':>9s}  SEM ENERGIA")
            mudou = True
        elif depois != antes:
            print(f"  {sigla:7s}{antes:6.0f} m{depois:7.0f} m  {' -> '.join(caminho)}")
            mudou = True
    if not mudou:
        print("  Nenhuma rota mudou.")


# ----------------------------------------------------------------------------
# Consultas aos módulos e às conexões
# ----------------------------------------------------------------------------

def listar_modulos():
    print("\n=== LISTA DE MÓDULOS ===")
    print(f"{'Sigla':6s}{'Módulo':30s}{'Prioridade':11s}{'Consumo':>9s}  Status")
    for sigla in rd.siglas(REDE):
        dados = REDE["estado"][sigla]
        print(f"{sigla:6s}{nome(sigla):30s}{dados['prioridade']:11s}"
              f"{dados['consumo_kw']:6.1f} kW  {dados['status']}")
    total = sum(dados["consumo_kw"] for dados in REDE["estado"].values())
    print(f"Consumo total da colônia: {total:.1f} kW")


def consultar_modulo():
    print("\n=== CONSULTA DE MÓDULO ===")
    sigla = ler_modulo("Digite a sigla do módulo: ")
    if sigla is None:
        return

    dados = REDE["estado"][sigla]
    print(f"\nMódulo: {sigla} - {nome(sigla)}")
    print(f"Prioridade: {dados['prioridade']}")
    print(f"Consumo: {dados['consumo_kw']} kW")
    print(f"Capacidade: {dados['capacidade']}")
    print(f"Comunicação: {dados['mensagens_h']} mensagens por hora")
    print(f"Status: {dados['status']}")

    # as conexões diretas saem da lista de conexões, comparando origem e destino
    print("Conexões diretas:")
    for origem, destino, distancia, tempo in REDE["conexoes"]:
        if sigla in (origem, destino):
            vizinho = destino if origem == sigla else origem
            print(f"  {vizinho:5s}{nome(vizinho):30s}{distancia:4.0f} m  {tempo:.0f} ms")


def visualizar_conexoes():
    print("\n=== CONEXÕES DA INFRAESTRUTURA ===")
    for origem, destino, distancia, tempo in REDE["conexoes"]:
        print(f"{origem:4s} <-> {destino:4s} | "
              f"Distância: {distancia:.0f} m | Tempo: {tempo:.0f} ms")


def consultar_matriz():
    print("\n=== MATRIZ DE ADJACÊNCIA (distância em metros; 0 = sem conexão direta) ===")
    matriz = rd.montar_matriz(REDE)
    siglas = rd.siglas(REDE)

    # cada coluna ocupa 5 caracteres, para o cabeçalho ficar alinhado com os valores
    print("     " + "".join(f"{sigla:>5s}" for sigla in siglas))
    for sigla, linha in zip(siglas, matriz):
        print(f"{sigla:5s}" + "".join(f"{valor:5.0f}" for valor in linha))


def consultar_lista_adjacencia():
    print("\n=== LISTA DE ADJACÊNCIA ===")
    vizinhos = rd.montar_adjacencia(REDE)

    for modulo, conexoes in vizinhos.items():
        print(f"{modulo:5s}: {', '.join(conexoes)}")


# ----------------------------------------------------------------------------
# Algoritmos de grafos
# ----------------------------------------------------------------------------

def buscar_modulos():
    print("\n=== BUSCA EM LARGURA (BFS) ===")
    origem = ler_modulo("Digite a sigla do módulo de origem: ")
    if origem is None:
        return

    vizinhos = rd.montar_adjacencia(REDE)
    ordem, niveis = al.bfs(vizinhos, origem)

    print("\nOrdem de visitação:")
    print(", ".join(ordem))

    # a BFS visita por camadas: primeiro os vizinhos, depois os vizinhos dos vizinhos
    print("\nDistância em saltos a partir da origem:")
    for saltos in range(max(niveis.values()) + 1):
        camada = [modulo for modulo in ordem if niveis[modulo] == saltos]
        print(f"{saltos} salto(s): {', '.join(camada)}")

    print(f"\nTotal de módulos alcançados: {len(ordem)}")


def percorrer_rede():
    print("\n=== BUSCA EM PROFUNDIDADE (DFS) ===")
    origem = ler_modulo("Digite a sigla do módulo de origem: ")
    if origem is None:
        return

    vizinhos = rd.montar_adjacencia(REDE)
    ordem = al.dfs(vizinhos, origem)

    # a DFS segue um caminho até o fim antes de voltar e tentar outro
    print("\nOrdem de visitação:")
    print(", ".join(ordem))
    print(f"\nTotal de módulos alcançados: {len(ordem)}")


def encontrar_caminho_minimo():
    print("\n=== CAMINHO MÍNIMO (DIJKSTRA) ===")

    origem = ler_modulo("Digite o módulo de origem: ")
    if origem is None:
        return
    destino = ler_modulo("Digite o módulo de destino: ")
    if destino is None:
        return

    print("\nCritério de otimização:")
    print("1 - Menor distância (energia)")
    print("2 - Menor tempo (dados)")

    opcao = input("Escolha o critério: ").strip()

    if opcao == "1":
        peso = "distancia"
    elif opcao == "2":
        peso = "tempo"
    else:
        print("Opção inválida!")
        return

    caminho, custo = al.caminho_minimo(REDE, origem, destino, peso)

    if caminho is None:
        print("Não existe caminho entre os módulos.")
    else:
        print(f"\nCaminho de {nome(origem)} até {nome(destino)}:")
        print(" -> ".join(caminho))
        print(f"Custo total: {custo:g} {rd.UNIDADES[peso]}")


def consultar_metricas():
    print("\n=== MÉTRICAS DA INFRAESTRUTURA ===")
    dados = al.metricas(REDE)

    print(f"Quantidade de módulos: {dados['modulos']}")
    print(f"Quantidade de conexões: {dados['conexoes']}")
    print(f"Densidade da rede: {dados['densidade']:.1%} das conexões possíveis")
    print(f"Grau médio de conexões: {dados['grau_medio']:.2f}")
    print(f"Média de saltos entre módulos: {dados['saltos_medios']:.2f}")
    print(f"Quantidade de componentes conectados: {dados['grupos']}")

    print("\n=== CONEXÕES POR MÓDULO ===")
    for modulo, grau in dados["graus"].items():
        print(f"{modulo:5s}: {grau} conexão(ões)")


def identificar_conexoes_criticas():
    print("\n=== ANÁLISE DE CONEXÕES CRÍTICAS ===")

    # uma conexão é crítica quando a falha dela deixa algum módulo isolado
    criticas = al.conexoes_criticas(REDE)

    if not criticas:
        print("Nenhuma conexão crítica identificada.")
        return

    for origem, destino, isolados in criticas:
        print(f"\nConexão crítica: {origem} <-> {destino}")
        print("Módulos isolados se ela falhar:", ", ".join(isolados))


def identificar_modulos_criticos():
    print("\n=== ANÁLISE DE MÓDULOS CRÍTICOS ===")

    # um módulo é crítico quando a parada dele divide a rede em grupos separados
    criticos = al.modulos_criticos(REDE)

    if not criticos:
        print("Nenhum módulo crítico identificado.")
        return

    for modulo, grupos in criticos:
        print(f"\nMódulo crítico: {modulo} - {nome(modulo)}")
        print("Grupos resultantes da indisponibilidade:")

        for indice, grupo in enumerate(grupos, start=1):
            print(f"Grupo {indice}: {', '.join(grupo)}")


# ----------------------------------------------------------------------------
# Modelagem matemática
# ----------------------------------------------------------------------------

def analisar_perdas():
    print("\n=== PERDAS DE ENERGIA NOS CABOS ===")
    print(f"A energia sai de {mo.FONTE} e chega a cada módulo pelo menor caminho (Dijkstra).")
    print("Perda em cada conexão: R * I², com R = 2 * rho * d / s  e  I = P / V")

    perdas = mo.perdas_rede(REDE)
    print(f"\nCabos de {mo.SECAO_ATUAL:.0f} mm², da conexão que mais perde para a que menos perde:")
    print(f"  {'Conexão':12s}{'Carga':>9s}{'Perda':>10s}")
    for a, b, carga, perda in sorted(perdas["por_conexao"], key=lambda item: -item[3]):
        if carga > 0:
            print(f"  {a + ' - ' + b:12s}{carga:6.1f} kW{perda * 1000:8.0f} W")
    reserva = [f"{a} - {b}" for a, b, carga, _ in perdas["por_conexao"] if carga == 0]
    if reserva:
        print(f"  Sem carga hoje (ficam como rota reserva): {', '.join(reserva)}")
    print()
    mostrar_perdas(perdas)

    horas = si.autonomia(REDE)
    print(f"\nAutonomia da bateria de {mo.CAPACIDADE_BATERIA_KWH:.0f} kWh com tudo ligado: "
          f"{horas:.1f} h (a noite marciana dura cerca de {NOITE_MARCIANA_H} h)")


def otimizar_bitola():
    print("\n=== OTIMIZAÇÃO: BITOLA IDEAL DOS CABOS ===")
    a, b = mo.coeficientes(REDE)
    print("Massa total trazida da Terra em função da bitola s (mm²):")
    print(f"  M(s) = a/s + b*s, com a = {a:.0f} e b = {b:.2f}")
    print("  a/s: painéis e baterias extras para repor a energia perdida nos cabos")
    print("  b*s: massa dos próprios cabos")

    # tabela com as bitolas vendidas: a derivada muda de sinal perto do ponto ótimo
    print(f"\n  {'Bitola':>8s}{'Perda':>10s}{'Eficiência':>12s}{'Massa total':>13s}{'Derivada':>10s}")
    for s in mo.SECOES_COMERCIAIS:
        perdas = mo.perdas_rede(REDE, s)
        marca = "  <- instalada hoje" if s == mo.SECAO_ATUAL else ""
        print(f"  {s:4d} mm²{perdas['perdida_kw']:7.2f} kW{perdas['eficiencia']:11.1%}"
              f"{mo.massa(s, a, b):10.0f} kg{mo.derivada(s, a, b):10.1f}{marca}")

    exata = mo.secao_otima(a, b)
    encontrada, passos = mo.gradiente_descendente(a, b)
    comercial = mo.melhor_comercial(a, b)
    print(f"\nPonto crítico, M'(s) = 0:      s* = raiz(a/b) = {exata:.2f} mm²")
    print(f"Derivada segunda em s*:        {2 * a / exata ** 3:.3f} (positiva, então é mínimo)")
    print(f"Gradiente descendente:         {encontrada:.2f} mm² em {passos} passos, "
          f"saindo de {mo.SECAO_ATUAL:.0f} mm²")
    print(f"Bitola comercial mais próxima: {comercial} mm²")

    economia = mo.massa(mo.SECAO_ATUAL, a, b) - mo.massa(comercial, a, b)
    antes, depois = mo.perdas_rede(REDE), mo.perdas_rede(REDE, comercial)
    print(f"\nTrocar {mo.SECAO_ATUAL:.0f} mm² por {comercial} mm²: {economia:.0f} kg a menos para "
          f"lançar, perda de {antes['perdida_kw']:.2f} para {depois['perdida_kw']:.2f} kW "
          f"e eficiência de {antes['eficiencia']:.1%} para {depois['eficiencia']:.1%}.")


# ----------------------------------------------------------------------------
# Simulações de situações operacionais
# ----------------------------------------------------------------------------

def simular_falha_conexao():
    print("\n=== SIMULAÇÃO: FALHA EM UMA CONEXÃO ===")
    a = ler_modulo("Primeiro módulo da conexão: ")
    if a is None:
        return
    b = ler_modulo("Segundo módulo da conexão: ")
    if b is None:
        return
    if not any(rd.mesma_conexao(c, a, b) for c in REDE["conexoes"]):
        print("Não existe conexão direta entre esses dois módulos.")
        return

    resultado = si.falha_conexao(REDE, a, b)
    print(f"\nCabo {a} - {b} rompido:")
    mostrar_rotas(resultado["rotas"])
    print("\nDepois da falha:")
    mostrar_perdas(resultado["perdas_depois"])
    print(f"  (antes: eficiência de {resultado['perdas_antes']['eficiencia']:.1%})")


def simular_manutencao():
    print("\n=== SIMULAÇÃO: MÓDULO EM MANUTENÇÃO ===")
    sigla = ler_modulo("Módulo em manutenção: ")
    if sigla is None:
        return
    if sigla == mo.FONTE:
        print(f"{nome(sigla)} é a fonte da rede: sem ele, nenhum módulo recebe energia.")
        print("Por isso ele é o primeiro candidato a ganhar uma unidade reserva.")
        return

    resultado = si.manutencao_modulo(REDE, sigla)
    print(f"\n{nome(sigla)} desligado e sem repassar energia:")
    mostrar_rotas(resultado["rotas"])
    print("\nDurante a manutenção:")
    mostrar_perdas(resultado["perdas_depois"])


def simular_racionamento():
    print("\n=== SIMULAÇÃO: RACIONAMENTO DE ENERGIA ===")
    total = sum(dados["consumo_kw"] for dados in REDE["estado"].values())
    print(f"Consumo normal da colônia: {total:.1f} kW")
    disponivel = ler_numero("Energia disponível (kW): ")
    if disponivel is None:
        return

    resultado = si.racionamento(REDE, disponivel)
    print()
    for grupo, rotulo in ((resultado["ligados"], "LIGADO   "), (resultado["desligados"], "DESLIGADO")):
        for sigla in grupo:
            dados = REDE["estado"][sigla]
            print(f"  {rotulo} {sigla:5s}{nome(sigla):30s}{dados['consumo_kw']:5.1f} kW"
                  f"  {dados['prioridade']}")
    print(f"Sobra: {resultado['sobra_kw']:.1f} kW")

    vitais_fora = [s for s in resultado["desligados"] if REDE["estado"][s]["prioridade"] == "Crítica"]
    if vitais_fora:
        print(f"ALERTA: módulo crítico sem energia: {', '.join(vitais_fora)}")
    if resultado["ligados"]:
        horas = si.autonomia(REDE, resultado["ligados"])
        print(f"Autonomia da bateria nesse modo: {horas:.1f} h "
              f"(com tudo ligado: {si.autonomia(REDE):.1f} h)")


def simular_expansao():
    print("\n=== SIMULAÇÃO: NOVA CONEXÃO ===")
    a = ler_modulo("Primeiro módulo: ")
    if a is None:
        return
    b = ler_modulo("Segundo módulo: ")
    if b is None:
        return
    if a == b or any(rd.mesma_conexao(c, a, b) for c in REDE["conexoes"]):
        print("Escolha dois módulos diferentes que ainda não tenham conexão direta.")
        return
    distancia = ler_numero("Comprimento do cabo (m): ")
    if distancia is None:
        return
    tempo = ler_numero("Tempo de transmissão (ms): ")
    if tempo is None:
        return

    resultado = si.expansao(REDE, a, b, distancia, tempo)
    antes, depois = resultado["criticas_antes"], resultado["criticas_depois"]
    print(f"\nConexões críticas: de {len(antes)} para {len(depois)}")
    for x, y, isolados in depois:
        print(f"  ainda crítica: {x} - {y} (isola {', '.join(isolados)})")
    print(f"Eficiência da distribuição: de {resultado['perdas_antes']['eficiencia']:.1%} "
          f"para {resultado['perdas_depois']['eficiencia']:.1%}")
    cabo = mo.DENSIDADE * 2 * distancia * mo.SECAO_ATUAL
    print(f"Custo: {cabo:.0f} kg de cabo de {mo.SECAO_ATUAL:.0f} mm²")


# ----------------------------------------------------------------------------
# Menu principal
# ----------------------------------------------------------------------------

def executar_sistema():
    print("\nSIGIC iniciado com sucesso!")

    while True:
        print("\n===================================")
        print("       SISTEMA SIGIC")
        print("===================================")
        print("1 - Listar módulos")
        print("2 - Consultar módulo")
        print("3 - Visualizar conexões")
        print("4 - Consultar matriz de adjacência")
        print("5 - Consultar lista de adjacência")
        print("6 - Buscar módulos (BFS)")
        print("7 - Percorrer rede (DFS)")
        print("8 - Encontrar caminho mínimo (Dijkstra)")
        print("9 - Consultar métricas da infraestrutura")
        print("10 - Identificar conexões críticas")
        print("11 - Identificar módulos críticos")
        print("12 - Analisar perdas de energia nos cabos")
        print("13 - Otimizar a bitola dos cabos")
        print("14 - Simular falha em uma conexão")
        print("15 - Simular módulo em manutenção")
        print("16 - Simular racionamento de energia")
        print("17 - Simular nova conexão")
        print("0 - Encerrar sistema")
        print("===================================")

        opcao = input("\nEscolha uma opção: ").strip()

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
        elif opcao == "12":
            analisar_perdas()
        elif opcao == "13":
            otimizar_bitola()
        elif opcao == "14":
            simular_falha_conexao()
        elif opcao == "15":
            simular_manutencao()
        elif opcao == "16":
            simular_racionamento()
        elif opcao == "17":
            simular_expansao()
        elif opcao == "0":
            print("\nSIGIC encerrado. Até mais!")
            break
        else:
            print("\nOpção inválida! Tente novamente.")


if __name__ == "__main__":
    try:
        executar_sistema()
    except (EOFError, KeyboardInterrupt):
        # Ctrl+C ou fim da entrada encerram o sistema sem mensagem de erro
        print("\nSIGIC encerrado. Até mais!")
