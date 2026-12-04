# SIGIC — Sistema Inteligente de Gerenciamento da Infraestrutura da Colônia

## 1. Apresentação do projeto

O SIGIC (Sistema Inteligente de Gerenciamento da Infraestrutura da Colônia) é um sistema desenvolvido em Python para representar, consultar e analisar as conexões entre os módulos de infraestrutura da colônia fictícia Aurora Siger.

O projeto utiliza conceitos de estruturas de dados e algoritmos de grafos para representar a rede de infraestrutura, consultar informações dos módulos, identificar caminhos mínimos e analisar a conectividade da rede.

A implementação reúne o sistema principal, a definição da rede, os algoritmos de grafos, a modelagem matemática das perdas de energia e as simulações de situações operacionais.

### Equipe

| Integrante | RM |
|---|---|
| Guilherme Augusto Ciconi Torquato | RM574912 |
| Jessica Marques Nazareth da Silva | RM575170 |
| Julio Cesar Victorio Fernandes | RM574452 |
| Matheus Luiz Neiva Rossilho Moysés | RM574836 |
| Nicolas Jordão Souza | RM575020 |

## 2. Objetivos

- Representar a infraestrutura da colônia por meio de grafos.
- Organizar os módulos e suas conexões.
- Permitir consultas sobre os módulos e a rede.
- Aplicar algoritmos de busca em grafos.
- Identificar caminhos de menor custo.
- Analisar conexões e módulos críticos.
- Apresentar métricas relacionadas à estrutura da rede.
- Modelar a perda de energia nos cabos e otimizar a bitola.
- Simular falhas, manutenção, racionamento e expansão da rede.

## 3. Tecnologias utilizadas

- Python 3, apenas com a biblioteca padrão.
- Estruturas de dados: listas, tuplas, matrizes e dicionários.
- Algoritmos de grafos: BFS, DFS e Dijkstra.
- Ambiente de desenvolvimento: Visual Studio Code.

## 4. Organização dos arquivos

| Arquivo | Descrição |
|---|---|
| `codigo_fonte.py` | Sistema principal, menu interativo e consultas. |
| `algoritmos.py` | Implementação dos algoritmos de grafos e análises da rede. |
| `rede.py` | Leitura dos dados e construção da representação da rede. |
| `modelagem.py` | Modelagem matemática das perdas nos cabos e otimização da bitola. |
| `simulacoes.py` | Simulações de falha, manutenção, racionamento e expansão. |
| `test_sigic.py` | Testes por meio de verificações com `assert`. |
| `rede_colonia.pdf` | Relatório de definição da rede, com o mapa dos módulos e conexões. |
| `documentacao_complementar.pdf` | Relatório de sustentabilidade e governança da infraestrutura. |
| `link_video.txt` | Link do vídeo de apresentação. |
| `arquivos_auxiliares/modulos.csv` | Módulos e suas características. |
| `arquivos_auxiliares/conexoes.csv` | Conexões com distância e tempo. |
| `arquivos_auxiliares/exemplo_execucao.txt` | Exemplo de execução do sistema. |
| `README.md` | Documentação do projeto. |

## 5. Representação da infraestrutura

A infraestrutura é representada como um grafo não direcionado, no qual:

- Os vértices representam os módulos da colônia.
- As arestas representam as conexões entre os módulos.
- Os pesos representam distâncias ou tempos de conexão.

A estrutura de dados utiliza um dicionário com três elementos principais:

- `modulos`: lista de tuplas com os dados fixos de cada módulo (sigla e nome). A tupla foi escolhida porque esses dados não mudam durante a execução.
- `estado`: dicionário com as informações operacionais de cada módulo (consumo, prioridade, capacidade, comunicação e status). O dicionário permite buscar um módulo diretamente pela sigla.
- `conexoes`: lista de tuplas (origem, destino, distância, tempo). A lista mantém a ordem do arquivo e é fácil de percorrer e de copiar nas simulações.

Os dados são lidos dos arquivos `modulos.csv` e `conexoes.csv`, que seguem a definição apresentada em `rede_colonia.pdf`. Os valores são fictícios e foram estimados para a simulação.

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
| 12 | Analisar perdas de energia nos cabos e a autonomia da bateria. |
| 13 | Otimizar a bitola dos cabos. |
| 14 | Simular falha em uma conexão. |
| 15 | Simular módulo em manutenção. |
| 16 | Simular racionamento de energia. |
| 17 | Simular nova conexão. |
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

## 9. Modelagem matemática

O fenômeno modelado é a perda de energia nos cabos. Todo cabo tem resistência, então parte da energia vira calor no caminho. Cabo mais grosso perde menos, mas pesa mais, e cada quilo levado a Marte custa caro.

### 9.1 Fórmulas e variáveis

| Fórmula | Significado |
|---|---|
| `R = 2 * rho * d / s` | Resistência da conexão. `rho` é a resistividade do alumínio, `d` a distância em metros e `s` a bitola em mm². O 2 conta a ida e a volta. |
| `I = P / V` | Corrente para entregar a potência `P` na tensão `V` de 400 V. |
| `perda = R * I²` | Potência perdida na conexão. |
| `M(s) = a / s + b * s` | Massa total trazida da Terra em função da bitola: `a / s` são os painéis e baterias extras para repor a perda e `b * s` é a massa dos cabos. |

A potência que passa em cada conexão vem do grafo: cada módulo recebe energia do Armazenamento (ARM) pelo menor caminho calculado com Dijkstra.

### 9.2 Análise e otimização

A derivada `M'(s) = -a / s² + b` mostra quanto a massa muda ao engrossar o cabo. Enquanto ela é negativa, engrossar compensa. Quando fica positiva, o cabo passa a pesar mais do que economiza. O ponto ótimo é onde `M'(s) = 0`, ou seja, `s* = raiz(a / b)`, e a derivada segunda positiva confirma que é um mínimo. O sistema também encontra o mesmo ponto por gradiente descendente.

Com os dados da rede, o ponto ótimo fica em 30,03 mm² e a bitola comercial mais próxima é 35 mm². Trocar os cabos de 16 mm² por 35 mm² reduz a perda de 3,43 kW para 1,57 kW, eleva a eficiência de 92,3% para 96,3% e economiza 106 kg de massa total.

A tensão, a bitola instalada e a massa de painéis e baterias por kW são premissas da equipe, registradas como constantes em `modelagem.py`.

## 10. Simulações operacionais

| Simulação | O que responde |
|---|---|
| Falha em uma conexão | Quais módulos ficam sem energia e quais rotas ficam mais longas. |
| Módulo em manutenção | Como a energia é redistribuída quando um módulo para de repassá-la. |
| Racionamento de energia | Quais módulos continuam ligados, seguindo a prioridade, e quanto dura a bateria. |
| Nova conexão | Se a expansão reduz as conexões críticas e quanto cabo ela custa. |

Cada simulação trabalha em uma cópia da rede, sem alterar a original. Um exemplo completo está em `arquivos_auxiliares/exemplo_execucao.txt`.

## 11. Execução do sistema

Para executar o SIGIC, é necessário ter Python 3 instalado.

Abra o terminal na pasta `FASE4-ATIVIDADE` e execute:

```bash
python codigo_fonte.py
```

O menu principal será exibido no terminal. Digite o número correspondente à funcionalidade desejada.

Para encerrar, selecione a opção `0`.

## 12. Execução dos testes

O arquivo `test_sigic.py` contém verificações automatizadas utilizando a instrução `assert`.

Para executar os testes, utilize:

```bash
python test_sigic.py
```

Quando todas as verificações forem aprovadas, será exibida a mensagem:

```text
Todos os testes passaram.
```
## 13. Sustentabilidade e governança

As análises do SIGIC foram usadas para propor melhorias na infraestrutura da colônia:

- **Pontos frágeis:** a ligação GER–ARM é a única ponte entre a geração e o resto da base. Simulando duas conexões novas (GER–HAB e COM–LAB), as conexões críticas caem de 3 para 1.
- **Prioridades:** a análise detalha as três prioridades do sistema em quatro níveis: a prioridade Crítica vira os níveis 1 (suporte à vida) e 2 (geração, armazenamento e controle), a Alta é o nível 3 e a Média é o nível 4. Habitação, oxigênio e centro médico nunca são desligados, e o laboratório é o primeiro corte em caso de falta de energia.
- **Energia:** com o modo economia, a autonomia da bateria sobe de 4,6 para quase 8 horas. Essa conta usa só os 190 kWh acima da reserva de alerta (50 kWh) e o consumo dos módulos. As simulações do menu usam os 240 kWh e somam as perdas nos cabos, por isso mostram 5,3 horas com tudo ligado e 8,6 horas no racionamento com 28 kW.
- **Governança:** o sistema sugere rotas e cortes, mas decisões que afetam suporte à vida passam pelo Centro de Controle.

A análise completa está em `documentacao_complementar.pdf`.

## 14. Considerações finais

O SIGIC aplica conceitos fundamentais da Ciência da Computação na representação e análise de uma infraestrutura interconectada.

A utilização de estruturas de dados, algoritmos de busca e caminhos mínimos, somada à modelagem matemática e às simulações, permite avaliar a conectividade, a eficiência energética e a disponibilidade da rede.

A implementação foi organizada em arquivos separados, favorecendo a modularização, a manutenção e a integração das contribuições dos integrantes da equipe.
