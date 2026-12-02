# SIGIC · Algoritmos de grafos (Fase 4)

Parte de grafos do Sistema Inteligente de Gerenciamento da Infraestrutura da Colônia. As demais partes (infraestrutura e diagrama, interface, modelagem e documentação) entram nesta mesma pasta.

## Como executar

Só é preciso o Python 3, sem instalar nada. A partir desta pasta:

```
python exemplo_grafos.py   # mostra um exemplo de cada algoritmo
python test_grafos.py      # roda os testes
```

| Arquivo | O que faz |
|---|---|
| [algoritmos.py](algoritmos.py) | BFS, DFS, Dijkstra, pontos críticos e métricas da rede |
| [rede.py](rede.py) | Formato da rede, matriz e lista de adjacência, cópias da rede com falhas |
| [exemplo_grafos.py](exemplo_grafos.py) | Rede provisória e exemplo de execução |
| [test_grafos.py](test_grafos.py) | Testes com `assert`, só com a biblioteca padrão |

## Formato da rede

Os algoritmos recebem a rede como um dicionário:

```python
rede = {
    "modulos":  [("ARM", ...), ("CTRL", ...)],          # tuplas; a sigla vem primeiro
    "estado":   {"ARM": {"consumo_kw": 1.5, "status": "ativo"}},
    "conexoes": [("ARM", "CTRL", 150.0, 2.0)],          # origem, destino, distância (m), tempo (ms)
}
```

O grafo é não direcionado, porque energia e dados circulam nos dois sentidos. A rede de [exemplo_grafos.py](exemplo_grafos.py), com 10 módulos e 12 conexões, é provisória: quando os módulos e os pesos da colônia forem definidos, basta trocar os dados, e os valores esperados nos testes mudam junto.

## Algoritmos

Todos foram escritos pela equipe, sem bibliotecas de grafos.

| Algoritmo | Para que o SIGIC usa |
|---|---|
| **BFS** (busca em largura) | Explorar a rede em camadas e contar quantas conexões separam dois módulos. Também confere se todos os módulos continuam alcançáveis depois de uma falha |
| **DFS** (busca em profundidade) | Percorrer a rede e separar os grupos de módulos que ficaram isolados uns dos outros |
| **Dijkstra** | Achar o caminho de menor custo entre dois módulos, por distância (energia) ou por tempo (dados) |

A BFS e a DFS usam a lista de adjacência, porque só precisam saber quem é vizinho de quem. O Dijkstra usa a matriz de adjacência, porque precisa do peso de cada conexão. Ele é a versão simples: a cada rodada escolhe o módulo aberto com o menor custo, fecha esse módulo e tenta melhorar o custo dos vizinhos. Para uma rede deste tamanho, percorrer a lista inteira a cada rodada é rápido o bastante.

O mesmo par de módulos pode ter rotas diferentes conforme o peso. Na rede provisória, do Centro de Controle ao Centro Médico:

```
energia (menor distância):  CTRL -> MED                 140 m
dados (menor tempo):        CTRL -> HAB -> OXI -> MED   6 ms, contra 9 ms da conexão direta
```

Quando não existe ligação entre origem e destino, `caminho_minimo` devolve `(None, infinito)` em vez de dar erro.

## Conexões críticas e eficiência

**Conexões críticas.** O sistema retira uma conexão de cada vez e roda a BFS. Se algum módulo deixa de ser alcançado, a conexão é crítica. Com os módulos é igual: retira um de cada vez e conta os grupos com a DFS.

**Eficiência.** `metricas` resume a rede com o número de módulos e conexões, a densidade (conexões existentes sobre as possíveis), o grau médio e a média de saltos entre dois módulos, calculada com uma BFS por módulo.

Saída de `exemplo_grafos.py` com a rede provisória:

```
BFS a partir de ARM (módulos por número de saltos)
  0 salto(s): ARM
  1 salto(s): GER, CTRL, HAB
  2 salto(s): REC, MED, COM, OXI
  3 salto(s): LAB, AGR

DFS a partir de ARM (ordem de visita)
  ARM, GER, REC, CTRL, HAB, OXI, MED, LAB, AGR, COM

Dijkstra
  ARM até MED (distancia): ARM -> CTRL -> MED  [290 m]
  CTRL até MED (distancia): CTRL -> MED  [140 m]
  CTRL até MED (tempo): CTRL -> HAB -> OXI -> MED  [6 ms]

Conexões críticas (se falharem, isolam módulos)
  GER-ARM: isola GER, REC
  GER-REC: isola REC
  CTRL-COM: isola COM

Módulos críticos (se pararem, dividem a rede)
  GER: rede dividida em 2 grupos
  ARM: rede dividida em 2 grupos
  CTRL: rede dividida em 2 grupos

Eficiência da rede
  10 módulos, 12 conexões, densidade 27%
  grau médio 2.4, média de 2.38 saltos entre dois módulos

Falha na conexão CTRL-COM
  ARM até COM (distancia): sem caminho
  grupos de módulos: 2
```
