# SIGIC — Sistema Inteligente de Gerenciamento da Infraestrutura da Colônia

## 1. Apresentação do projeto

O SIGIC (Sistema Inteligente de Gerenciamento da Infraestrutura da Colônia) é um sistema desenvolvido em Python para representar, consultar e analisar as conexões entre os módulos de infraestrutura da colônia fictícia Aurora Siger.

O projeto utiliza conceitos de estruturas de dados e algoritmos de grafos para representar a rede de infraestrutura, consultar informações dos módulos, identificar caminhos mínimos e analisar a conectividade da rede.

A implementação atual reúne o sistema principal e a contribuição de algoritmos de grafos. Outras partes do projeto serão integradas conforme a entrega dos demais integrantes da equipe.

## 2. Objetivos

- Representar a infraestrutura da colônia por meio de grafos.
- Organizar os módulos e suas conexões.
- Permitir consultas sobre os módulos e a rede.
- Aplicar algoritmos de busca em grafos.
- Identificar caminhos de menor custo.
- Analisar conexões e módulos críticos.
- Apresentar métricas relacionadas à estrutura da rede.

## 3. Tecnologias utilizadas

- Python 3
- Estruturas de dados: listas, tuplas, matrizes e dicionários.
- Algoritmos de grafos: BFS, DFS e Dijkstra.
- Ambiente de desenvolvimento: Visual Studio Code.

## 4. Organização dos arquivos

| Arquivo | Descrição |
|---|---|
| `codigo_fonte.py` | Sistema principal, menu interativo e consultas. |
| `algoritmos.py` | Implementação dos algoritmos de grafos e análises da rede. |
| `rede.py` | Funções de construção e manipulação da representação da rede. |
| `exemplo_grafos.py` | Dados da rede utilizada como exemplo. |
| `test_grafos.py` | Testes dos algoritmos por meio de verificações com `assert`. |
| `README.md` | Documentação do projeto. |

## 5. Representação da infraestrutura

A infraestrutura é representada como um grafo não direcionado, no qual:

- Os vértices representam os módulos da colônia.
- As arestas representam as conexões entre os módulos.
- Os pesos representam distâncias ou tempos de conexão.

A estrutura de dados utiliza um dicionário com três elementos principais:

- `modulos`: relação dos módulos existentes.
- `estado`: informações operacionais, como consumo energético e status.
- `conexoes`: relações entre os módulos, com distância e tempo.

### 5.1 Lista de adjacência

A lista de adjacência organiza os vizinhos de cada módulo, facilitando a consulta das conexões e a execução dos algoritmos de busca.

### 5.2 Matriz de adjacência

A matriz de adjacência representa as conexões entre todos os pares de módulos. Os valores armazenados podem representar distância ou tempo.

## 6. Funcionalidades do sistema principal

O arquivo `codigo_fonte.py` reúne um menu interativo para utilização do SIGIC.

O sistema disponibiliza as seguintes opções:

| Opção | Funcionalidade |
|---|---|
| 1 | Listar módulos da infraestrutura. |
| 2 | Consultar informações de um módulo. |
| 3 | Visualizar conexões da rede. |
| 4 | Consultar matriz de adjacência. |
| 5 | Consultar lista de adjacência. |
| 6 | Realizar busca em largura (BFS). |
| 7 | Realizar busca em profundidade (DFS). |
| 8 | Encontrar caminho mínimo utilizando Dijkstra. |
| 9 | Consultar métricas da rede. |
| 10 | Identificar conexões críticas. |
| 11 | Identificar módulos críticos. |
| 0 | Encerrar o sistema. |

O menu permite que o usuário realize consultas e análises sem precisar executar diretamente as funções dos arquivos auxiliares.

## 7. Algoritmos implementados

### 7.1 Busca em largura (BFS)

O algoritmo BFS (Breadth-First Search) percorre a rede por níveis, visitando primeiro os módulos mais próximos da origem.

No SIGIC, permite identificar a ordem de visitação, os níveis de distância em número de conexões e a quantidade de módulos alcançados.

### 7.2 Busca em profundidade (DFS)

O algoritmo DFS (Depth-First Search) percorre a rede explorando um caminho até onde for possível antes de retornar e explorar outras conexões.

É utilizado para percorrer a infraestrutura e auxiliar na identificação de componentes conectados.

### 7.3 Algoritmo de Dijkstra

O algoritmo de Dijkstra identifica caminhos de menor custo entre dois módulos.

No SIGIC, o usuário pode escolher o critério de otimização:

- Distância, em metros.
- Tempo, em milissegundos.

O sistema apresenta o caminho encontrado e o custo total correspondente.

### 7.4 Componentes conexos

A análise de componentes conexos permite identificar grupos de módulos que permanecem conectados entre si.

Essa análise auxilia na avaliação da continuidade da infraestrutura.

## 8. Análises da rede

### 8.1 Métricas

O sistema calcula:

- Quantidade de módulos.
- Quantidade de conexões.
- Densidade da rede.
- Grau médio dos vértices.
- Grau individual de cada módulo.
- Média de saltos entre módulos alcançáveis.
- Quantidade de componentes conexos.

### 8.2 Conexões críticas

O sistema verifica o impacto da remoção individual de cada conexão sobre a conectividade da rede, identificando aquelas cuja retirada provoca a separação de módulos em grupos.

### 8.3 Módulos críticos

O sistema avalia o impacto da retirada de cada módulo, identificando situações em que sua indisponibilidade divide a infraestrutura em diferentes componentes.

## 9. Execução do sistema

Para executar o SIGIC, é necessário ter Python 3 instalado.

Abra o terminal na pasta `FASE4-ATIVIDADE` e execute:

```bash
python codigo_fonte.py
```

O menu principal será exibido no terminal. Digite o número correspondente à funcionalidade desejada.

Para encerrar, selecione a opção `0`.

## 10. Execução dos testes

O arquivo `test_grafos.py` contém verificações automatizadas utilizando a instrução `assert`.

Para executar os testes, utilize:

```bash
python test_grafos.py
```

Quando todas as verificações forem aprovadas, será exibida a mensagem:

```text
Todos os testes passaram.
```

## 11. Dados de exemplo e integração

A implementação atual utiliza uma rede de exemplo definida em `exemplo_grafos.py`, com dez módulos e doze conexões.

Esses dados são provisórios e servem para demonstrar o funcionamento dos algoritmos e das funcionalidades do sistema.

A integração definitiva deverá considerar os módulos, as conexões, os parâmetros operacionais e as informações da infraestrutura definidos pela equipe.

## 12. Considerações finais

O SIGIC aplica conceitos fundamentais da Ciência da Computação na representação e análise de uma infraestrutura interconectada.

A utilização de estruturas de dados, algoritmos de busca e caminhos mínimos permite explorar diferentes aspectos da conectividade e da disponibilidade da rede.

A implementação foi organizada em arquivos separados, favorecendo a modularização, a manutenção e a integração das contribuições dos integrantes da equipe.

O projeto permanece em desenvolvimento, aguardando a integração das demais partes previstas na atividade.