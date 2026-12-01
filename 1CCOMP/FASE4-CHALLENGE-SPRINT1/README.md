# Centro Inteligente de Monitoramento de Ativos (CMA) · Challenge Motiva · Sprint 1

## Equipe NexoTech

| Integrante | RM |
|---|---|
| Guilherme Augusto Ciconi Torquato | RM574912 |
| Jessica Marques Nazareth da Silva | RM575170 |
| Julio Cesar Victorio Fernandes | RM574452 |
| Matheus Luiz Neiva Rossilho Moysés | RM574836 |
| Nicolas Jordão Souza | RM575020 |

Opções de aprofundamento escolhidas: **1A** (análise de equipamentos), **2C** (índice de saúde), **3A** (regras de diagnóstico e priorização) e **3B** (tendência por regressão linear). O diagrama de arquitetura, pedido na opção 3C, também está no documento.

## 1. Problema e contexto

A Motiva é uma empresa brasileira de infraestrutura de mobilidade, com atuação nos segmentos rodoviário, ferroviário e metroviário. No setor rodoviário, diferentes equipamentos tecnológicos apoiam o monitoramento das vias e as atividades operacionais, contribuindo para a segurança e a continuidade dos serviços. Entre eles estão as câmeras de monitoramento (CFTV), os painéis de mensagens variáveis (PMV), os sistemas de análise de tráfego (SAT), as estações meteorológicas (SCA) e os telefones de emergência (Callbox).

O desafio está em reunir e interpretar as informações geradas por esses equipamentos, que podem estar distribuídas em diferentes sistemas e registros. Sem uma visão integrada, torna-se mais difícil identificar anomalias, distinguir alarmes por relevância e reconhecer sinais de degradação antes que comprometam o funcionamento dos ativos.

Nesse contexto, o Challenge propõe o desenvolvimento de um **Centro Inteligente de Monitoramento de Ativos (CMA)**, orientado à integração de dados e ao apoio às decisões de manutenção.

**Problema central:** Como transformar dados de condição de ativos rodoviários em decisões de manutenção preditiva, rastreáveis e orientadas por risco, por meio de um Centro Inteligente de Monitoramento de Ativos?

## 2. Frente 1 · Equipamentos, falhas e tipos de manutenção (opção 1A)

### 2.1 Equipamentos rodoviários

Os equipamentos tecnológicos utilizados nas operações rodoviárias desempenham funções distintas, mas complementares. Seu funcionamento contribui para o acompanhamento das condições da rodovia, a comunicação com os usuários, a identificação de ocorrências e o suporte às decisões operacionais.

Para esta análise, foram considerados cinco tipos de equipamentos:

**a) Câmeras de monitoramento (CFTV)**

Permitem acompanhar visualmente as condições da rodovia e auxiliar na identificação de acidentes, veículos parados e outras ocorrências. Contribuem para o monitoramento operacional e para o suporte à resposta a incidentes.

**b) Painéis de mensagens variáveis (PMV)**

São utilizados para transmitir informações, orientações e alertas aos motoristas. Contribuem para a comunicação com os usuários e para a divulgação de informações relevantes sobre as condições da via.

**c) Sistemas de análise de tráfego (SAT)**

Coletam informações sobre o fluxo de veículos, como volume e velocidade. Esses dados apoiam o acompanhamento das condições do tráfego e a identificação de alterações no fluxo rodoviário.

**d) Estações meteorológicas (SCA)**

Registram informações sobre as condições meteorológicas, como temperatura, umidade, precipitação e vento. Esses dados auxiliam na identificação de condições climáticas que podem interferir na operação rodoviária.

**e) Telefones de emergência (Callbox)**

Permitem que os usuários solicitem auxílio em situações de emergência. São recursos de comunicação importantes para o atendimento e o encaminhamento de ocorrências.

### 2.2 Possíveis falhas, dados monitoráveis e impactos operacionais

A análise das condições dos equipamentos deve considerar não apenas sua disponibilidade ou conexão com o sistema, mas também sua capacidade de cumprir adequadamente a função para a qual foram instalados.

| Equipamento | Possíveis falhas | Dados que podem ser monitorados | Consequências da indisponibilidade |
|---|---|---|---|
| **CFTV** | Perda de imagem, baixa qualidade, falha de alimentação ou comunicação. | Estado de conexão, última comunicação, disponibilidade do vídeo, qualidade da imagem, alarmes e histórico de manutenção. | Dificuldade para identificar ou confirmar acidentes e outras ocorrências na rodovia. |
| **PMV** | Painel apagado, falha de módulos, interrupção de comunicação ou exibição de mensagens incorretas. | Estado de funcionamento, última comunicação, alarmes, temperatura e confirmação da mensagem exibida. | Motoristas podem deixar de receber orientações importantes ou receber informações inadequadas. |
| **SAT** | Falha de sensores, contagens incorretas, classificação inadequada ou interrupção na transmissão de dados. | Volume de veículos por intervalo, velocidade, classificação, ausência de registros e valores inconsistentes. | Redução da capacidade de acompanhar o tráfego e identificar alterações no fluxo de veículos. |
| **SCA** | Leituras incorretas, falha de sensores, perda de comunicação ou ausência de atualização. | Temperatura, umidade, precipitação, vento, visibilidade, última atualização e consistência das leituras. | Dificuldade para identificar condições meteorológicas adversas e apoiar decisões operacionais. |
| **Callbox** | Falha no botão, ausência de comunicação, problemas de alimentação ou bateria e falha no atendimento. | Testes periódicos de chamada, estado de comunicação, tensão da bateria, alarmes e histórico de manutenção. | Usuários podem não conseguir solicitar auxílio pelo equipamento, provocando atrasos na comunicação de emergências. |

### 2.3 Importância da qualidade dos dados

Um equipamento conectado não necessariamente está funcionando de maneira adequada. Uma câmera pode transmitir imagens com baixa qualidade; um painel pode permanecer ligado e exibir informações incorretas; um sistema de tráfego pode transmitir dados inconsistentes.

Por isso, o monitoramento deve considerar a qualidade, a atualização e a coerência das informações, além do estado de conexão. Essa abordagem permite identificar problemas que poderiam passar despercebidos em uma verificação limitada à disponibilidade do equipamento.

### 2.4 Diferenças entre manutenção corretiva, preventiva e preditiva

As estratégias de manutenção diferem principalmente quanto ao momento da intervenção e aos critérios utilizados para identificar a necessidade de reparo ou substituição dos componentes.

| Tipo de manutenção | Característica | Benefícios | Limitações |
|---|---|---|---|
| **Corretiva** | Realizada após a identificação de uma falha. | Restabelece o funcionamento do equipamento. | Pode provocar indisponibilidade e exigir intervenções emergenciais. |
| **Preventiva** | Realizada em intervalos de tempo ou ciclos previamente definidos. | Reduz a possibilidade de falhas inesperadas e permite planejar intervenções. | Pode gerar intervenções desnecessárias ou não identificar problemas surgidos entre os períodos de inspeção. |
| **Preditiva** | Baseada no acompanhamento das condições e do comportamento do equipamento. | Permite identificar sinais de degradação e planejar intervenções antes da ocorrência de uma falha funcional. | Depende da qualidade dos dados, do histórico de funcionamento e de critérios confiáveis de análise. |

### 2.5 Benefícios do monitoramento contínuo

O acompanhamento contínuo das condições dos ativos permite observar alterações no funcionamento, identificar comportamentos fora do padrão e acompanhar tendências de degradação.

Quando essas informações são organizadas e analisadas ao longo do tempo, podem contribuir para:

- Identificar anomalias com maior antecedência.
- Reconhecer falhas que não são percebidas apenas pelo estado de conexão.
- Acompanhar a evolução das condições dos equipamentos.
- Planejar intervenções de manutenção de forma mais adequada.
- Reduzir o risco de indisponibilidade inesperada.
- Apoiar decisões considerando a condição do ativo e seu impacto operacional.

### 2.6 Síntese da análise e relação com o CMA

A análise dos equipamentos demonstra que cada ativo possui uma função específica na operação rodoviária e, consequentemente, diferentes possibilidades de falha e impactos operacionais. Por isso, o acompanhamento de suas condições exige indicadores compatíveis com suas características e funções.

Nesse cenário, o **Centro Inteligente de Monitoramento de Ativos (CMA)** busca integrar informações, identificar anomalias, acompanhar indicadores de saúde e apoiar a priorização das intervenções de manutenção considerando riscos e impactos operacionais.

O levantamento apresentado nesta etapa fornece uma base técnica para a definição dos indicadores de condição dos equipamentos e para o desenvolvimento das próximas etapas da solução.

## 3. Dados usados para acompanhar os equipamentos

### 3.1 De onde vêm os dados

Todos os dados deste trabalho são **simulados pela equipe**. Nenhum valor veio da Motiva. As rodovias e os quilômetros servem só para dar uma localização a cada ativo, e as coordenadas são aproximadas.

A base é gerada pelo script [`dados/gerar_base.py`](dados/gerar_base.py), que usa apenas a biblioteca padrão do Python e uma semente fixa. Rodar o script de novo produz exatamente os mesmos arquivos, então todo número deste README pode ser refeito por qualquer pessoa:

```bash
python3 dados/gerar_base.py
```

São 18 equipamentos acompanhados por 12 meses, de dezembro de 2025 a novembro de 2026.

### 3.2 Como os registros estão organizados

A base tem três arquivos, ligados pelo identificador do ativo (`ativo_id`):

| Arquivo | O que guarda | Linhas |
|---|---|---|
| [`ativos.csv`](dados/ativos.csv) | cadastro: uma linha por equipamento | 18 |
| [`ocorrencias.csv`](dados/ocorrencias.csv) | cada falha, reparo, manutenção preventiva e inspeção | 373 |
| [`historico.csv`](dados/historico.csv) | resumo de cada equipamento em cada mês | 216 |

O histórico mensal não é sorteado à parte: ele é **calculado a partir das ocorrências**. O script confere, ao final, que o total de falhas do histórico é igual ao número de falhas registradas (136).

**Cadastro (`ativos.csv`)**

| Coluna | Significado |
|---|---|
| `ativo_id` | identificador único, com o tipo no prefixo (ex.: `PMV-002`) |
| `tipo` | CFTV, PMV, SAT, SCA ou Callbox |
| `rodovia`, `km`, `sentido`, `local` | onde o equipamento está e o que há naquele ponto |
| `latitude`, `longitude` | posição aproximada, para o mapa do painel |
| `data_instalacao` | de onde sai a idade do equipamento |
| `criticidade` | alta, média ou baixa: o impacto de ficar sem o equipamento naquele ponto |
| `estado_operacional` | situação em 30/11/2026: operando, operando com restrição ou fora de operação |
| `cenario_simulado` | comportamento usado na simulação (normal, degradação ou crítico) |

A **criticidade** não mede a condição do equipamento, e sim o quanto ele faz falta. Um painel de mensagens antes de uma serra com neblina é de criticidade alta mesmo funcionando perfeitamente; um Callbox em trecho rural pode estar em péssimo estado e ter criticidade baixa. Separar as duas coisas é o que permite cruzar condição e impacto nas regras de priorização (seção 6).

A coluna `cenario_simulado` existe só porque os dados são simulados: ela é o gabarito que permite conferir se o índice de saúde e as regras enxergam o que foi colocado na base. Em um sistema real ela não existiria.

**Ocorrências (`ocorrencias.csv`)**

| Coluna | Significado |
|---|---|
| `ocorrencia_id` | identificador do registro |
| `ativo_id` | equipamento a que o registro pertence |
| `data` | dia do registro |
| `tipo` | `falha`, `manutencao_corretiva`, `manutencao_preventiva` ou `inspecao` |
| `descricao` | o que falhou, ou o resultado da inspeção |
| `duracao_h` | horas que o equipamento ficou parado (falha) ou que o serviço levou |

No período há 136 falhas, 135 manutenções corretivas, 30 preventivas e 72 inspeções. Há uma corretiva a menos que o número de falhas porque uma falha do `PMV-002` ainda estava aberta na data de referência.

**Histórico mensal (`historico.csv`)**

| Coluna | Significado |
|---|---|
| `ativo_id`, `mes` | equipamento e mês (AAAA-MM) |
| `horas_mes` | total de horas do mês |
| `horas_indisponivel` | soma das horas parado por falha no mês |
| `disponibilidade_pct` | 100 × (1 − horas indisponível ÷ horas do mês) |
| `alarmes` | quantidade de alarmes emitidos no mês |
| `falhas` | quantidade de falhas no mês |
| `horas_reparo_media` | horas indisponível ÷ falhas: tempo médio para voltar a funcionar |
| `dias_desde_preventiva` | dias, no fim do mês, desde a última manutenção preventiva |

### 3.3 Os 18 equipamentos

| Ativo | Tipo | Rodovia e km | Local | Criticidade | Estado em 30/11/2026 | Cenário simulado |
|---|---|---|---|---|---|---|
| CFTV-001 | CFTV | SP-348 km 23 norte | trecho urbano de tráfego intenso | alta | operando | normal |
| CFTV-002 | CFTV | SP-348 km 48 sul | serra, sujeito a neblina | alta | operando com restrição | degradação |
| CFTV-003 | CFTV | SP-330 km 62 norte | trecho rural | baixa | operando | normal |
| CFTV-004 | CFTV | SP-330 km 26 sul | acesso a marginal | média | operando | crítico |
| CFTV-005 | CFTV | SP-348 km 95 norte | praça de pedágio | média | operando | normal |
| PMV-001 | PMV | SP-348 km 30 norte | antes de saída para rota alternativa | alta | operando | normal |
| PMV-002 | PMV | SP-348 km 52 sul | serra, sujeito a neblina | alta | fora de operação | crítico |
| PMV-003 | PMV | SP-330 km 38 norte | trecho urbano | média | operando | degradação |
| PMV-004 | PMV | SP-330 km 88 sul | trecho rural | baixa | operando | normal |
| SAT-001 | SAT | SP-348 km 40 norte | trecho de tráfego intenso | média | operando | normal |
| SAT-002 | SAT | SP-330 km 55 sul | trecho rural | baixa | operando com restrição | degradação |
| SAT-003 | SAT | SP-348 km 120 norte | trecho rural | baixa | operando | normal |
| SCA-001 | SCA | SP-348 km 50 sul | serra, sujeito a neblina | alta | operando | normal |
| SCA-002 | SCA | SP-330 km 72 norte | baixada sujeita a alagamento | média | operando | degradação |
| SCA-003 | SCA | SP-348 km 150 sul | trecho rural | baixa | operando | normal |
| CBX-001 | Callbox | SP-348 km 49 sul | serra, sem sinal de celular | alta | operando com restrição | degradação |
| CBX-002 | Callbox | SP-330 km 80 norte | trecho rural | baixa | operando | crítico |
| CBX-003 | Callbox | SP-348 km 110 norte | trecho rural | média | operando | normal |

### 3.4 Os três cenários

Cada equipamento segue um de três comportamentos, que correspondem às situações pedidas no enunciado:

- **Normal** (10 ativos): falha rara, poucos alarmes, preventiva em dia a cada seis meses.
- **Degradação** (5 ativos): começa parecido com o normal e piora mês a mês. Falhas, alarmes e tempo de reparo crescem em linha reta ao longo do ano.
- **Crítico** (3 ativos): já começa o período com falhas frequentes e reparos demorados, e a preventiva está vencida desde antes de dezembro de 2025.

A tabela compara o primeiro e o último trimestre. Os números saem do `historico.csv`.

| Cenário | Ativos | Período | Disponibilidade média | Falhas por mês | Alarmes por mês | Dias sem preventiva |
|---|---|---|---|---|---|---|
| normal | 10 | dez/2025 a fev/2026 | 100,0% | 0,07 | 3,6 | 94 |
| normal | 10 | set a nov/2026 | 100,0% | 0,03 | 4,4 | 94 |
| degradação | 5 | dez/2025 a fev/2026 | 99,8% | 0,27 | 5,9 | 120 |
| degradação | 5 | set a nov/2026 | 97,6% | 1,33 | 15,6 | 66 |
| crítico | 3 | dez/2025 a fev/2026 | 93,6% | 2,11 | 17,3 | 332 |
| crítico | 3 | set a nov/2026 | 84,6% | 2,67 | 28,1 | 606 |

O cenário de degradação é o mais importante para o CMA. No começo do ano esses equipamentos são quase indistinguíveis dos normais (99,8% de disponibilidade), e é a evolução no tempo que mostra o problema. É essa evolução que a regressão linear da seção 7 procura.

Dois equipamentos foram incluídos de propósito para representar a situação descrita no enunciado, em que a quantidade de alarmes engana:

- **`CFTV-005`** emitiu 174 alarmes no ano, mais que qualquer equipamento normal, e teve 0 falhas. Muitos alarmes, nenhum risco imediato.
- **`CFTV-002`** fechou novembro com 12 alarmes no mês, menos que o `CFTV-005`, mas sua disponibilidade caiu de 99,5% para 92,4% e ele acumulou 10 falhas. Parece estável pelo número de alarmes, e está se degradando em um ponto de criticidade alta.

Um indicador baseado só em contagem de alarmes colocaria esses dois na ordem errada.

### 3.5 Exemplos de registros

Quatro meses do `CFTV-002` no histórico:

| ativo_id | mes | horas_indisponivel | disponibilidade_pct | alarmes | falhas | horas_reparo_media | dias_desde_preventiva |
|---|---|---|---|---|---|---|---|
| CFTV-002 | 2025-12 | 4.0 | 99.5 | 6 | 1 | 4.0 | 81 |
| CFTV-002 | 2026-04 | 0 | 100.0 | 8 | 0 | 0.0 | 19 |
| CFTV-002 | 2026-08 | 0 | 100.0 | 14 | 0 | 0.0 | 142 |
| CFTV-002 | 2026-11 | 54.5 | 92.4 | 12 | 4 | 13.6 | 51 |

Últimos registros do mesmo equipamento nas ocorrências:

| ocorrencia_id | ativo_id | data | tipo | descricao | duracao_h |
|---|---|---|---|---|---|
| OC-0346 | CFTV-002 | 2026-11-11 | falha | perda do sinal de vídeo | 18.0 |
| OC-0347 | CFTV-002 | 2026-11-11 | manutencao_corretiva | reparo após falha | 18.0 |
| OC-0349 | CFTV-002 | 2026-11-14 | inspecao | desgaste observado | 1.0 |
| OC-0372 | CFTV-002 | 2026-11-30 | falha | falha na fonte de alimentação | 12.5 |
| OC-0373 | CFTV-002 | 2026-11-30 | manutencao_corretiva | reparo após falha | 12.5 |

### 3.6 Limites da simulação

- O histórico é mensal. Um sistema real receberia alarmes e leituras em tempo quase contínuo.
- Uma falha que atravessa a virada do mês tem todas as horas contadas no mês em que começou.
- Os alarmes são só contados por mês; não há um registro individual para cada alarme.
- Os valores foram escolhidos para separar bem os três cenários. Dados reais teriam mais ruído e casos ambíguos.

## 4. Frente 2 · Índice de saúde e organização dos registros (opção 2C)

> **A preencher (Guilherme).** Variáveis, pesos justificados, fórmula do índice de 0 a 100 e cálculo em três equipamentos da base; organização dos registros com busca e ordenação.

## 5. Arquitetura do CMA

![Arquitetura do CMA](docs/arquitetura-cma.png)

O CMA foi dividido em cinco camadas. Cada uma recebe o resultado da anterior, o que permite desenvolver e testar uma de cada vez.

| Camada | Responsabilidade | O que entrega |
|---|---|---|
| 1. Fontes de dados | Equipamentos em campo informam estado e alarmes; a equipe de manutenção registra falhas, reparos, preventivas e inspeções; o cadastro diz o que é cada ativo, onde está e qual a sua criticidade. | registros brutos |
| 2. Aquisição | Recebe os registros, confere se os campos obrigatórios existem e se as datas fazem sentido, descarta duplicados e padroniza os nomes. | registros conferidos |
| 3. Organização | Guarda cadastro, ocorrências e histórico mensal ligados pelo `ativo_id`. Permite buscar um equipamento pelo identificador e ordenar por qualquer indicador. | base consultável |
| 4. Análise e decisão | Calcula o índice de saúde de cada equipamento, estima a tendência do índice no tempo e cruza o resultado com a criticidade para chegar a uma ação recomendada. | índice, previsão e prioridade |
| 5. Apresentação | Mostra os resultados no painel e entrega à manutenção uma fila ordenada por prioridade. | painel e fila de manutenção |

**Fluxo das informações.** Os dados sobem das fontes para a aquisição e, depois de conferidos, ficam na base. A análise lê dois tipos de informação: o histórico, que alimenta o índice de saúde, e a criticidade, que entra direto no diagnóstico. O índice alimenta a tendência, e os dois chegam ao diagnóstico, que decide a ação. O painel recebe índices e previsões; a fila de manutenção recebe as prioridades.

**O ciclo se fecha.** Quando a manutenção executa um serviço, ele volta ao sistema como um novo registro de manutenção. No mês seguinte o índice do equipamento reflete o reparo, e é assim que se consegue verificar se a recomendação funcionou. Essa é a rastreabilidade pedida na pergunta central do Challenge: toda recomendação pode ser ligada aos dados que a geraram e ao que aconteceu depois.

**Por que essa divisão.** A validação fica separada da análise porque um registro errado (data no futuro, equipamento que não existe no cadastro) contaminaria o índice sem que ninguém percebesse. O índice fica separado das regras porque são decisões diferentes: o índice responde "como está o equipamento" e as regras respondem "o que fazer com ele", e a segunda depende da criticidade, que não tem relação com a condição.

## 6. Regras de diagnóstico e priorização (opção 3A)

> **A preencher (Nicolas).** Matriz índice × criticidade com as ações monitorar, inspecionar, programar manutenção e priorizar atendimento; três exemplos (normal, atenção e crítico) com equipamentos da base.

## 7. Tendência e previsão (opção 3B)

### 7.1 Objetivo

O índice de saúde da seção 4 mostra como cada equipamento está em um mês. Ele não mostra para onde o equipamento está indo. A seção 3.4 já mostrou por que isso importa: no começo do ano os ativos em degradação são quase iguais aos normais, e só a evolução ao longo dos meses revela o problema. Esta seção mede essa evolução com **regressão linear simples** e estima em quantos meses o índice deve cruzar o limite crítico.

A FHWA separa a análise descritiva, que descreve condições atuais e tendências, da análise preditiva, que usa modelos matemáticos para fazer afirmações sobre o estado futuro de um sistema. Um dos exemplos de pergunta preditiva dados no relatório é quais dispositivos podem falhar nos próximos três meses [[1]](https://highways.dot.gov/sites/fhwa.dot.gov/files/FHWA-HRT-24-091.pdf). O índice da seção 4 é descritivo. A tendência é o primeiro passo do CMA em direção ao preditivo.

### 7.2 Dados usados

A análise não precisa de dados novos. Ela usa o `historico.csv` e calcula o índice de cada equipamento em cada um dos 12 meses (dezembro de 2025 a novembro de 2026), com a fórmula da seção 4:

$$
ISA = 0{,}40D + 0{,}25A + 0{,}20F + 0{,}15M
$$

| Componente | Coluna do histórico | Regra |
|---|---|---|
| D, disponibilidade | `disponibilidade_pct` | usada diretamente (o mês faz o papel da janela de 30 dias) |
| A, alarmes | `alarmes` | 100 × (1 − mín(alarmes ÷ 10; 1)) |
| F, falhas | `falhas` | 100 × (1 − mín(falhas ÷ 5; 1)) |
| M, preventiva | `dias_desde_preventiva` | atraso = dias desde a preventiva − 182, nunca negativo (preventiva semestral, seção 3.4); 100 × (1 − mín(atraso ÷ 30; 1)) |

Exemplo para o `SAT-002` em novembro de 2026: disponibilidade de 93,3%, 18 alarmes, 4 falhas e 73 dias desde a preventiva (sem atraso). Assim, D = 93,3, A = 0, F = 20 e M = 100, e o ISA = 0,40 × 93,3 + 0,25 × 0 + 0,20 × 20 + 0,15 × 100 = **56,32**.

> As regras de A, F e M devem ser as mesmas da seção 4. Se os limites do índice mudarem, basta alterar as constantes no início de [`analise/tendencia.py`](analise/tendencia.py), e a tendência é recalculada.

### 7.3 Método

A regressão linear simples ajusta aos 12 pontos a reta que deixa a menor soma dos erros ao quadrado (mínimos quadrados). O manual de estatística do NIST a descreve como o método de modelagem mais usado [[2]](https://itl.nist.gov/div898/handbook/pmd/section1/pmd141.htm). A FHWA observa que modelos simples de regressão já permitem construir previsões e recomenda dominar a estatística descritiva antes de partir para aprendizado de máquina [[1]](https://highways.dot.gov/sites/fhwa.dot.gov/files/FHWA-HRT-24-091.pdf). Ajustar uma reta à degradação de um indicador e prolongá-la até um limite também é a base do modelo de degradação linear usado em manutenção preditiva para estimar a vida útil remanescente [[3]](https://www.mathworks.com/help/predmaint/ref/lineardegradationmodel.html).

$$
\widehat{ISA} = a + b \cdot x
$$

| Símbolo | Significado | Cálculo |
|---|---|---|
| $x$ | mês, de 0 (dez/2025) a 11 (nov/2026) | variável independente |
| $y$ | ISA do mês | variável dependente |
| $b$ | inclinação: pontos de ISA perdidos ou ganhos por mês | $\sum (x_i - \bar{x})(y_i - \bar{y}) \div \sum (x_i - \bar{x})^2$ |
| $a$ | ISA estimado no mês 0 | $\bar{y} - b\,\bar{x}$ |
| $R^2$ | quanto da variação do ISA a reta explica (0 a 1) | $1 - \sum (y_i - \hat{y}_i)^2 \div \sum (y_i - \bar{y})^2$ |
| $s_e$ | desvio dos resíduos: quanto os pontos costumam se afastar da reta | $\sqrt{\sum (y_i - \hat{y}_i)^2 \div (n - 2)}$ |

A reta cruza um limite $L$ no mês $t_L = (L - a) \div b$. Subtraindo o mês atual (11), temos quantos meses faltam. O limite usado é **50**, a entrada na condição crítica da seção 4.

### 7.4 Regras de interpretação

O histórico mensal tem bastante ruído. Uma única falha a mais em um mês tira 4 pontos do índice (0,20 × 20), e os alarmes variam bastante de um mês para outro. Por isso as regras foram calibradas para não confundir esse ruído com degradação. Elas são aplicadas nesta ordem:

| Ordem | Condição | Resultado |
|---|---|---|
| 1 | menos de 6 meses de histórico | sem previsão |
| 2 | ISA atual abaixo de 50 | já crítico: vale a regra da seção 6 |
| 3 | $s_e$ maior que 7 pontos | **variação alta**: os meses oscilam demais para uma reta; inspecionar |
| 4 | $b$ maior que −1 ponto/mês | **estável** |
| 5 | $R^2$ menor que 0,30 | queda sem padrão claro: acompanhar |
| 6 | reta cruza 50 em até 3 meses | **risco iminente**: sobe um nível de prioridade |
| 7 | reta cruza 50 em até 12 meses | **programar manutenção antes do limite** |
| 8 | cruza 50 depois de 12 meses | acompanhar |

Quando há projeção, a confiança é alta com $R^2$ a partir de 0,50 e média entre 0,30 e 0,50. Uma queda de −3 pontos/mês ou mais é chamada de degradação acelerada.

**Como os limites foram escolhidos:**

- **Inclinação mínima de −1 ponto/mês.** Nos equipamentos normais o desvio dos resíduos fica em torno de 4 pontos. Com 12 meses, isso dá um erro-padrão da inclinação de cerca de 4 ÷ √143 ≈ 0,33 ponto/mês. Uma queda de 1 ponto/mês é três vezes esse valor, ou seja, dificilmente é só ruído. Na base, a maior queda entre os normais é de −0,54.
- **Desvio máximo de 7 pontos.** Os normais ficam entre 1,5 e 5,3, e os em degradação entre 4,6 e 6,7. Acima de 7 só aparecem séries que pulam de meses sem falha para meses com três ou mais falhas, o que indica um problema crônico ou intermitente, e não um desgaste gradual.
- **Horizontes de 3 e 12 meses.** Três meses é o prazo que consideramos razoável para organizar uma intervenção (peça, equipe e liberação de faixa). Doze meses é o tamanho do histórico: projetar mais longe do que se observou é extrapolação pouco confiável.

Esses valores foram ajustados olhando a coluna `cenario_simulado`. Com dados reais, precisam ser revistos por tipo de equipamento. A tendência **só pode aumentar** a prioridade de um equipamento, nunca diminuí-la. Uma falha aberta, como a do `PMV-002`, continua sendo tratada pela regra da seção 6.

### 7.5 Exemplo: SAT-002

O `SAT-002` (SP-330 km 55, cenário de degradação) é o equipamento com a queda mais regular da base.

| Mês | dez | jan | fev | mar | abr | mai | jun | jul | ago | set | out | nov |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $x$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
| ISA | 92,50 | 80,00 | 80,68 | 80,80 | 85,00 | 75,00 | 68,74 | 75,00 | 70,16 | 66,12 | 70,32 | 56,32 |

1. $\bar{x} = 5{,}5$ e $\bar{y} = 75{,}05$
2. $\sum (x_i - \bar{x})(y_i - \bar{y}) = -338{,}24$ e $\sum (x_i - \bar{x})^2 = 143$
3. $b = -338{,}24 \div 143 = -2{,}37$ pontos por mês
4. $a = 75{,}05 - (-2{,}37 \times 5{,}5) = 88{,}06$
5. $R^2 = 0{,}79$ e $s_e = 4{,}58$: queda consistente, confiança alta
6. $t_{50} = (50 - 88{,}06) \div (-2{,}37) = 16{,}09$, ou seja, **5,1 meses depois de novembro**, por volta de abril de 2027

O `SAT-002` está em Atenção e, sem intervenção, deve chegar à condição crítica em cerca de cinco meses. O alerta é **programar manutenção antes do limite**. Os componentes de novembro mostram a causa: disponibilidade ainda alta (93,3), mas alarmes no máximo (A = 0) e quatro falhas no mês (F = 20).

### 7.6 Resultado para os 18 equipamentos

Gerado por `python3 analise/tendencia.py`, que também grava [`analise/tendencia.csv`](analise/tendencia.csv).

| Ativo | Cenário | Criticidade | ISA nov/26 | Condição | $b$ (pts/mês) | $R^2$ | $s_e$ | Meses até 50 | Alerta de tendência |
|---|---|---|---|---|---|---|---|---|---|
| PMV-002 | crítico | alta | 17,9 | Crítica | −1,23 | 0,15 | 11,2 | — | já crítico |
| CFTV-004 | crítico | média | 53,2 | Atenção | −0,86 | 0,16 | 7,6 | — | variação alta: inspecionar |
| CBX-002 | crítico | baixa | 54,4 | Atenção | +0,58 | 0,09 | 7,1 | — | variação alta: inspecionar |
| CFTV-002 | degradação | alta | 56,0 | Atenção | −1,55 | 0,43 | 6,7 | 10,1 | programar manutenção |
| SAT-002 | degradação | baixa | 56,3 | Atenção | −2,37 | 0,79 | 4,6 | 5,1 | programar manutenção |
| CBX-001 | degradação | alta | 61,0 | Atenção | −1,92 | 0,66 | 5,2 | 7,6 | programar manutenção |
| PMV-003 | degradação | média | 69,9 | Atenção | −0,66 | 0,18 | 5,4 | — | sem alerta (estável) |
| SCA-002 | degradação | média | 70,2 | Atenção | −1,87 | 0,53 | 6,6 | 8,4 | programar manutenção |
| CFTV-005 | normal | média | 75,0 | Atenção | −0,23 | 0,25 | 1,5 | — | sem alerta (estável) |
| PMV-004 | normal | baixa | 87,5 | Normal | −0,54 | 0,25 | 3,6 | — | sem alerta |
| CFTV-003 | normal | baixa | 88,3 | Normal | +0,05 | 0,00 | 5,3 | — | sem alerta |
| SAT-001 | normal | média | 92,5 | Normal | −0,10 | 0,03 | 2,4 | — | sem alerta |
| SAT-003 | normal | baixa | 92,5 | Normal | −0,09 | 0,01 | 3,2 | — | sem alerta |
| CFTV-001 | normal | alta | 95,0 | Normal | +0,03 | 0,00 | 4,4 | — | sem alerta |
| PMV-001 | normal | alta | 97,5 | Normal | +0,23 | 0,05 | 3,7 | — | sem alerta |
| SCA-003 | normal | baixa | 97,5 | Normal | −0,24 | 0,04 | 4,4 | — | sem alerta |
| SCA-001 | normal | alta | 100,0 | Normal | −0,29 | 0,07 | 4,1 | — | sem alerta |
| CBX-003 | normal | média | 100,0 | Normal | +0,15 | 0,03 | 3,1 | — | sem alerta |

![Tendência do ISA](docs/tendencia-isa.png)

**Comparação com o gabarito.** Nenhum dos dez equipamentos normais recebe alerta de tendência. Quatro dos cinco em degradação (`SAT-002`, `CBX-001`, `SCA-002` e `CFTV-002`) são apontados enquanto ainda estão acima de 50, entre 5 e 10 meses antes de cruzarem o limite. Os três críticos aparecem como "já crítico" ou "variação alta".

**O caso da seção 3.4.** O `CFTV-005` (174 alarmes no ano e nenhuma falha) fica em Atenção pelo índice, porque os alarmes zeram a nota A. Mas a reta é praticamente plana: não há degradação. Já o `CFTV-002`, com menos alarmes, perde 1,55 ponto por mês e deve cruzar 50 em cerca de 10 meses. A tendência coloca os dois na ordem certa, que um indicador baseado só em alarmes inverteria.

**O que a regressão não pegou.** O `PMV-003` está em degradação, mas a queda dele é lenta e irregular ($b = -0{,}66$, $R^2 = 0{,}18$) e não passa pelo filtro de −1 ponto/mês. Ele não fica sem atenção, porque o índice já o coloca na condição Atenção e as regras da seção 6 tratam disso. A tendência complementa o índice; não o substitui.

**Um cuidado com o último mês.** O `CFTV-002` fechou novembro com ISA 56,0, bem abaixo do valor da reta naquele mês (65,6), porque teve 4 falhas. A reta suaviza meses isolados, o que evita alarmes falsos, mas também demora a reagir a uma piora brusca. Por isso o painel mostra os pontos reais junto com a reta, e os alarmes em tempo real continuam necessários.

### 7.7 Como executar e testar

```bash
python3 analise/tendencia.py                    # tabela da seção 7.6 e analise/tendencia.csv
python3 -m unittest analise/test_tendencia.py   # 8 testes
python3 docs/gerar_graficos.py                  # figuras das seções 7 e 8 (requer matplotlib)
```

O cálculo usa apenas a biblioteca padrão do Python, como definido no plano da seção 10, e a regressão é feita pela fórmula, sem biblioteca pronta. Os testes conferem:

- a regressão numa reta conhecida;
- o índice nos três exemplos da seção 4 (96,83; 68,00; 22,50);
- a classificação sem arredondamento (79,995 é Atenção);
- o resultado contra o gabarito da base: normais sem alerta, os quatro em degradação apontados e o `PMV-002` crítico;
- os números do exemplo do `SAT-002`.

O matplotlib é usado só para desenhar as figuras deste documento.

### 7.8 Limitações

- **A degradação foi simulada em linha reta** (seção 3.4), o que favorece a regressão linear. Equipamentos reais podem se desgastar devagar e depois piorar de uma vez. Se, com dados reais, os resíduos mostrarem uma curva, vale testar um modelo exponencial e compará-lo com a reta.
- **Uma manutenção corretiva grande deveria reiniciar a série**, porque o equipamento volta a outro patamar. Como na base as corretivas são reparos pontuais, usamos os 12 meses inteiros. Na Sprint 2, a série deve passar a começar após uma substituição ou reforma.
- **Falhas súbitas** (raio, colisão, vandalismo) não deixam tendência. Para elas, o que vale são os alarmes e o estado operacional.
- **A previsão depende da qualidade dos dados.** A FHWA cita exatidão, completude, confiabilidade, relevância e atualidade como requisitos [[1]](https://highways.dot.gov/sites/fhwa.dot.gov/files/FHWA-HRT-24-091.pdf).

## 8. Painel operacional

### 8.1 O que o painel precisa responder

O painel foi pensado para o gestor de manutenção responder, numa tela só, a quatro perguntas: o que está ruim agora, o que vai piorar nos próximos meses, onde estão esses equipamentos e o que fazer primeiro.

A FHWA observa que os equipamentos de sistemas inteligentes de transporte normalmente não têm uma métrica de desempenho formalmente estabelecida. A saúde deles costuma ser acompanhada por condição, disponibilidade, confiabilidade, MTBF e MTTR [[4]](https://ops.fhwa.dot.gov/publications/fhwahop20025/fhwahop20025.pdf). Por isso o painel mostra o índice junto com os componentes que o formam, e não só o número final.

### 8.2 Simulação do painel com a base

A imagem abaixo foi gerada a partir da base e de `analise/tendencia.py`, com os resultados de novembro de 2026. Ela mostra a tela proposta; a versão interativa é construída na Sprint 2 (etapa 7 da seção 10).

![Painel operacional do CMA](docs/painel-cma.png)

| Área | Conteúdo | Para que serve |
|---|---|---|
| Filtros | rodovia, tipo, criticidade e período | valem para a tela inteira |
| Indicadores | total de ativos, quantos em cada condição, quantos com queda até 50 em 12 meses e quantos com variação alta | visão geral em poucos segundos; na base: 9 Normais, 8 em Atenção, 1 Crítico, 4 com queda prevista e 2 com variação alta |
| ① Tendência | ISA mensal do ativo selecionado, reta, projeção até 50, estatísticas da regressão e os componentes D, A, F e M do último mês | mostrar para onde o equipamento vai e por quê |
| ② Comparação | ISA de novembro de todos os ativos, do pior para o melhor, com uma seta de tendência | comparar os índices e ver onde agir |
| ③ Mapa | posição de cada ativo pela latitude e longitude do cadastro | ver se os problemas se concentram num trecho e planejar a rota da equipe |
| ④ Fila de manutenção | ativo, condição, criticidade, tendência, meses até 50 e ação | transformar o diagnóstico em ordem de trabalho |

### 8.3 Decisões de visualização

- **Gráfico de tendência.** Mostra os pontos reais e a reta juntos, com a projeção tracejada e o fundo colorido pelas faixas da seção 4. Assim o gestor vê o ritmo da queda e também um mês fora da curva, como o novembro do `CFTV-002`. Ao clicar num ativo na comparação, no mapa ou na fila, o gráfico passa a mostrar aquele equipamento.
- **Comparação em barras horizontais**, ordenadas do pior para o melhor. Os 18 identificadores ficam legíveis no eixo vertical, e quem precisa de atenção fica no topo. Ao lado de cada barra aparecem o valor, a condição e a seta: ↓ para queda de pelo menos 1 ponto por mês, → para estável e ~ para variação alta.
- **Condição indicada por cor, símbolo e texto** (● Normal, ▲ Atenção, ■ Crítica), para não depender só da cor (daltonismo, impressão em preto e branco).
- **Criticidade separada da condição.** No mapa, a condição define a cor e o símbolo, e a criticidade define o tamanho do marcador. Seguindo a seção 3.2, um ativo pode estar bem e ser crítico, ou estar mal e ter pouco impacto.
- **Mapa.** Usa as coordenadas do cadastro, que são aproximadas (seção 3.1). Na Sprint 2 ele vira um mapa interativo sobre a base cartográfica. É o tipo de visualização que a FHWA documenta em agências de transporte: mapas de pontos em SIG com ícones de status por cor e informações de ordem de serviço [[4]](https://ops.fhwa.dot.gov/publications/fhwahop20025/fhwahop20025.pdf).
- **Fila.** A ordem e as ações da imagem são um exemplo, porque as definitivas vêm das regras da seção 6. A proposta desta seção é como a tendência entra: dentro do mesmo nível de prioridade, vai primeiro quem chega antes a 50, e um "risco iminente" sobe o equipamento um nível. Como esperado pelo gabarito (seção 10), o `PMV-002` aparece no topo.

### 8.4 Implementação na Sprint 2

O painel corresponde às etapas 5 e 7 do plano da seção 10. Propomos:

| Necessidade | Ferramenta | Motivo |
|---|---|---|
| Cálculo do índice e da tendência | `analise/tendencia.py` (biblioteca padrão) | já existe e está testado |
| Interface do painel | Streamlit | monta a tela em Python, com filtros prontos, sem front-end separado |
| Gráficos interativos | Plotly | passar o mouse sobre um mês mostra o valor e os componentes |
| Mapa interativo | Folium | marcadores sobre o mapa real, com as informações do ativo ao clicar |

Essas são as bibliotecas que sugerimos para a escolha prevista na seção 10.

## 9. Papel da análise computacional e da Inteligência Artificial

O CMA combina três tipos de processamento, cada um com um papel diferente:

| Tipo | O que faz | Onde está | Pode ser explicado como |
|---|---|---|---|
| Regras e fórmulas fixas | validação dos registros, cálculo do índice, condição Normal/Atenção/Crítica, matriz condição × criticidade | seções 4 e 6 | "o índice é 56,32 porque D = 93,3, A = 0, F = 20 e M = 100" |
| Modelo ajustado aos dados | regressão linear do índice: a inclinação e o intercepto de cada equipamento vêm do histórico dele | seção 7 | "a reta perde 2,37 pontos por mês e chega a 50 em cerca de 5 meses" |
| Decisão humana | confirmar a ação, programar a equipe e registrar o serviço executado | fila e ciclo da seção 5 | o sistema recomenda; o gestor decide |

A regressão linear é a forma mais simples de **aprendizado supervisionado**. Ninguém escreve à mão a inclinação de cada equipamento: o modelo a aprende com os dados históricos, e isso é o que permite ao CMA fazer uma previsão em vez de apenas descrever o presente. Escolhemos o modelo mais simples de propósito. Cada número da previsão pode ser refeito com a tabela da seção 7.5, o que atende à exigência de decisões **rastreáveis** da pergunta central.

Modelos mais complexos (por exemplo, um classificador que estime a chance de falha no próximo mês a partir dos componentes) fazem sentido mais adiante. Para isso é preciso, antes, ter histórico real e comparar as previsões com as falhas que de fato aconteceram, contando alertas falsos e falhas não sinalizadas. O ciclo da seção 5, em que cada manutenção volta ao sistema como registro, é o que vai produzir esses dados. A IA, nessa visão, apoia a decisão do gestor e não a substitui.

## 10. Plano para a Sprint 2

Na Sprint 2 a proposta deste documento vira um protótipo que roda. A ordem segue as camadas da arquitetura, de baixo para cima, porque cada etapa depende da anterior.

| Ordem | Funcionalidade | Depende de | Responsável |
|---|---|---|---|
| 1 | Leitura e validação dos três arquivos da base | — | Matheus |
| 2 | Consulta: busca de um ativo pelo identificador e ordenação por indicador | 1 | Guilherme |
| 3 | Cálculo do índice de saúde por equipamento e por mês | 1 | Guilherme |
| 4 | Classificação e ação recomendada (índice × criticidade) | 3 | Nicolas |
| 5 | Regressão linear do índice e previsão de cruzamento do limite | 3 | Julio |
| 6 | Fila de manutenção ordenada por prioridade | 4 e 5 | Nicolas |
| 7 | Painel: tendência, comparação dos índices e mapa | 3 a 6 | Julio e Jessica |
| 8 | Testes com os três cenários e documentação | todos | Jessica e Matheus |

**Tecnologias.** Python 3, usando só a biblioteca padrão para leitura dos dados, índice, regras e regressão. A regressão linear simples será implementada com a fórmula, sem biblioteca pronta, para que a equipe saiba explicar cada passo da conta. Os dados continuam em CSV, que é suficiente para 18 ativos e pode ser aberto em qualquer planilha. Para os gráficos e o mapa do painel será usada uma biblioteca de visualização, a definir no início da Sprint 2.

**Como saber se funcionou.** A coluna `cenario_simulado` serve de gabarito: os dez equipamentos normais devem terminar classificados como normais, os cinco em degradação devem ser apontados antes de ficarem críticos, e o `PMV-002` (crítico, criticidade alta, fora de operação) deve aparecer no topo da fila.

## Estrutura do repositório

```
dados/
  gerar_base.py      gera os três arquivos abaixo
  ativos.csv
  ocorrencias.csv
  historico.csv
docs/
  arquitetura-cma.png
  arquitetura-cma.svg
  gerar_diagrama.py  desenha o diagrama
```

## Referências

> **A preencher (todos).** Cada fonte citada precisa ter sido aberta e conferida por quem a usou.

### Seções 7 a 9 (Julio)

1. SHAH, V.; PECHEUX, B.; KRAEMER, S.; LEDBETTER, G. **Predictive Analytics for Traffic Management Systems**. Washington, DC: Federal Highway Administration, 2024. (FHWA-HRT-24-091). Disponível em: https://highways.dot.gov/sites/fhwa.dot.gov/files/FHWA-HRT-24-091.pdf. Acesso em: 1 dez. 2026.

2. NIST/SEMATECH. **e-Handbook of Statistical Methods**: 4.1.4.1 Linear Least Squares Regression. Gaithersburg: National Institute of Standards and Technology. Disponível em: https://itl.nist.gov/div898/handbook/pmd/section1/pmd141.htm. Acesso em: 1 dez. 2026.

3. MATHWORKS. **linearDegradationModel**: Predictive Maintenance Toolbox. Natick: The MathWorks. Disponível em: https://www.mathworks.com/help/predmaint/ref/lineardegradationmodel.html. Acesso em: 1 dez. 2026.

4. BIRRIEL, E.; LUKASIK, D.; CLEARY, C.; CLARK, T.; MALONE, T. **Performance Measures and Health Index of Intelligent Transportation Systems Assets**. Washington, DC: Federal Highway Administration, 2022. (FHWA-HOP-20-025). Disponível em: https://ops.fhwa.dot.gov/publications/fhwahop20025/fhwahop20025.pdf. Acesso em: 1 dez. 2026.
