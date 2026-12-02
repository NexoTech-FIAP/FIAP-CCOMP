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

A Motiva é uma empresa brasileira de infraestrutura de mobilidade, com atuação nos segmentos rodoviário, ferroviário e metroviário. No setor rodoviário, diferentes equipamentos tecnológicos apoiam o monitoramento das vias e as atividades operacionais, contribuindo para a segurança e a continuidade dos serviços. Entre eles estão as câmeras de monitoramento (CFTV, circuito fechado de televisão), os painéis de mensagens variáveis (PMV), os sistemas de análise de tráfego (SAT), as estações meteorológicas (SCA) e os telefones de emergência (Callbox). As siglas são as usadas no enunciado do Challenge [8]; o contexto da empresa vem da página institucional da Motiva [7].

O desafio está em reunir e interpretar as informações geradas por esses equipamentos, que podem estar distribuídas em diferentes sistemas e registros. Sem uma visão integrada, torna-se mais difícil identificar anomalias, distinguir alarmes por relevância e reconhecer sinais de degradação antes que comprometam o funcionamento dos ativos.

Nesse contexto, o Challenge propõe o desenvolvimento de um **Centro Inteligente de Monitoramento de Ativos Rodoviários (CMA)**, orientado à integração de dados e ao apoio às decisões de manutenção.

**Problema central:** Como transformar dados de condição de ativos rodoviários em decisões de manutenção preditiva, rastreáveis e orientadas por risco, por meio de um Centro Inteligente de Monitoramento de Ativos?

## 2. Frente 1 · Equipamentos, falhas e tipos de manutenção (opção 1A)

### 2.1 Equipamentos rodoviários

Os equipamentos tecnológicos utilizados nas operações rodoviárias desempenham funções distintas, mas complementares. Seu funcionamento contribui para o acompanhamento das condições da rodovia, a comunicação com os usuários, a identificação de ocorrências e o suporte às decisões operacionais.

Para esta análise, foram considerados os cinco tipos de equipamentos citados no enunciado [8]. O relatório da FHWA sobre medidas de desempenho de ativos de sistemas inteligentes de transporte trata de dispositivos equivalentes: câmeras, painéis de mensagens, detectores de tráfego, estações meteorológicas e telefones de emergência [4].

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

As estratégias de manutenção diferem principalmente quanto ao momento da intervenção e aos critérios utilizados para identificar a necessidade de reparo ou substituição dos componentes. O guia de manutenção da FHWA agrupa as atividades em preventiva (iniciada por um cronograma), responsiva (iniciada pelo relato de uma falha, aqui chamada de corretiva) e emergencial [6]. A manutenção preditiva não faz parte dessa classificação; a descrição dela segue a ideia de análise preditiva do relatório [1], em que um modelo usa o histórico para estimar o estado futuro do equipamento.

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

Nesse cenário, o **CMA** busca integrar informações, identificar anomalias, acompanhar indicadores de saúde e apoiar a priorização das intervenções de manutenção considerando riscos e impactos operacionais.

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

No histórico mensal, as falhas, as horas indisponíveis, a disponibilidade, o tempo de reparo e os dias desde a preventiva são **calculados a partir das ocorrências**. O script confere, ao final, que o total de falhas do histórico é igual ao número de falhas registradas (136). A exceção são os alarmes: eles são sorteados mês a mês e existem só como contagem, sem um registro para cada alarme (seção 3.6).

**Cadastro (`ativos.csv`)**

| Coluna | Significado |
|---|---|
| `ativo_id` | identificador único, com o tipo no prefixo (ex.: `PMV-002`; o prefixo do Callbox é `CBX`) |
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

### 4.1 Objetivo e contexto

O CMA precisa transformar registros de equipamentos em informações comparáveis e úteis para a manutenção. Esta proposta define um **Índice de Saúde do Ativo (ISA)** entre 0 e 100: quanto maior o valor, melhores as condições observadas no período. O modelo é uma proposta inicial para discussão da equipe, não um padrão da Motiva nem uma fórmula validada em operação.

A FHWA apresenta disponibilidade, condição, histórico de manutenção e falhas como informações úteis para acompanhar ativos de sistemas inteligentes de transporte. A mesma fonte ressalta que a condição pode ser avaliada de diferentes maneiras; portanto, não existe uma única métrica universal para todos os dispositivos. [FHWA-HOP-20-025](https://ops.fhwa.dot.gov/publications/fhwahop20025/fhwahop20025.pdf)

### 4.2 Dados necessários

A FHWA recomenda manter um inventário atualizado, com identificação, localização, estado, características técnicas e histórico de manutenção, além de verificar a qualidade dos registros. [FHWA-HRT-25-031](https://highways.dot.gov/sites/fhwa.dot.gov/files/FHWA-HRT-25-031.pdf)

| Grupo | Campos propostos | Finalidade |
| --- | --- | --- |
| Cadastro | ID único, tipo, fabricante, modelo, data de instalação, rodovia, km, sentido e coordenadas | Identificar e localizar o ativo. |
| Operação | Estado atual, horário da última comunicação e histórico de tempo funcional e indisponível | Conhecer o funcionamento e calcular disponibilidade. |
| Ocorrências | ID do evento, ativo, início, fim, tipo, severidade, origem e descrição | Identificar alarmes relevantes e falhas. |
| Manutenção | ID da ordem, ativo, tipo, data prevista, data executada, ação e responsável | Consultar o histórico e verificar manutenção preventiva vencida. |
| Gestão | Criticidade operacional, motivo da classificação e responsável pela avaliação | Apoiar a priorização, separadamente do índice de saúde. |

O cálculo abaixo usa uma **janela móvel de 30 dias** encerrada no horário da avaliação. Em um exemplo de 30 dias completos, há 720 horas. O histórico deve conservar eventos e resultados anteriores; sobrescrever apenas o estado atual impediria analisar a evolução.

### 4.3 Variáveis e normalização

Cada componente recebe uma nota de 0 a 100. Os limites de 10 alarmes, 5 falhas e 30 dias são **hipóteses didáticas**, a calibrar por tipo de equipamento, histórico e especialistas. Não foram extraídos como limites recomendados pela FHWA.

| Componente | Dados de entrada e regra | Nota |
| --- | --- | --- |
| **D — disponibilidade** | Horas funcionais ÷ 720 × 100. Considerar funcional quando o serviço essencial do equipamento estiver comprovadamente funcionando; uma janela de 30 dias completos tem 720 h. | D = 100 × horas funcionais / 720 |
| **A — alarmes** | Quantidade de episódios distintos de alarme relevante iniciados na janela, após deduplicação; excluir alertas informativos. | A = 100 × (1 − mín(alarmes / 10, 1)) |
| **F — falhas** | Quantidade de ocorrências distintas de falha funcional confirmada iniciadas na janela. Uma falha com vários alarmes conta uma vez em F. | F = 100 × (1 − mín(falhas / 5, 1)) |
| **M — manutenção preventiva** | Dias de atraso da preventiva obrigatória mais antiga ainda pendente na data do cálculo. Se nenhuma estiver vencida, atraso = 0. | M = 100 × (1 − mín(dias de atraso / 30, 1)) |

Para D, períodos de indisponibilidade planejada contam como indisponíveis neste protótipo, e intervalos sobrepostos são contabilizados uma única vez. Um teste de conectividade, sozinho, não comprova que a função essencial esteja funcionando: por exemplo, uma câmera pode responder à rede e não transmitir imagem útil. A definição de funcionamento deve ser ajustada a cada tipo de ativo. A FHWA descreve o acompanhamento de disponibilidade e sugere registrar alarmes e reparos de equipamentos como câmeras. [FHWA-HOP-20-025](https://ops.fhwa.dot.gov/publications/fhwahop20025/fhwahop20025.pdf)

**Qualidade mínima:** calcular o ISA apenas se houver dados de funcionamento suficientes para cobrir pelo menos 95% da janela, histórico de alarmes e falhas disponível e dados confiáveis sobre preventivas. Se algum requisito faltar, exibir **“dados insuficientes”**, informar a lacuna e solicitar verificação; ausência de registro não significa ausência de falha. Esse limite de cobertura também é uma hipótese inicial. Dados ausentes não devem ser tratados como horas funcionais. A disponibilidade, quando calculada com cobertura parcial suficiente, usa horas funcionais divididas pelas horas com estado conhecido, e deve exibir a cobertura; os exemplos abaixo têm 100% de cobertura.

### 4.4 Fórmula proposta

$$
ISA = 0{,}40D + 0{,}25A + 0{,}20F + 0{,}15M
$$

Os pesos somam 1 e, com as notas limitadas entre 0 e 100, o resultado também fica nesse intervalo. A disponibilidade tem o maior peso (40%) porque mede a perda de serviço. Os alarmes (25%) ajudam a captar sinais antes da falha funcional, e as falhas confirmadas (20%) registram ocorrências já verificadas. O atraso da preventiva (15%) indica exposição adicional ao risco. Todos os pesos são escolhas iniciais da equipe a serem validadas.

Alarmes, falhas e indisponibilidade podem representar o mesmo evento. Assim, o modelo pode penalizá-lo mais de uma vez; é necessário revisar a correlação e os pesos com dados reais. O ISA **não é probabilidade de falha**, não estima vida útil restante e não prevê sozinho quando ocorrerá uma falha.

### 4.5 Exemplos didáticos

Os dados, locais e equipamentos a seguir são fictícios, vêm da pesquisa da Frente 2 e servem apenas para demonstrar o cálculo. Eles não fazem parte da base da seção 3 (o `PMV-02` daqui não é o `PMV-002` da base). Todos têm registros completos para as 720 horas e uma avaliação de preventiva disponível.

| Ativo | Tipo e localização fictícia | Horas funcionais | Alarmes relevantes | Falhas confirmadas | Atraso da preventiva |
| --- | --- | --- | --- | --- | --- |
| CFTV-01 | Câmera, rodovia A, km 10 | 708 | 1 | 0 | 0 dias |
| PMV-02 | Painel de mensagens variáveis, rodovia A, km 25 | 648 | 5 | 2 | 15 dias |
| SCA-03 | Estação meteorológica, rodovia B, km 40 | 360 | 9 | 5 | 45 dias |

| Ativo | D | A | F | M | ISA | Condição proposta |
| --- | --- | --- | --- | --- | --- | --- |
| CFTV-01 | 98,33 | 90 | 100 | 100 | **96,83** | Normal |
| PMV-02 | 90 | 50 | 60 | 50 | **68,00** | Atenção |
| SCA-03 | 50 | 10 | 0 | 0 | **22,50** | Crítica |

**Demonstração para o PMV-02:** D = 648/720 × 100 = 90; A = 100 × (1 − 5/10) = 50; F = 100 × (1 − 2/5) = 60; M = 100 × (1 − 15/30) = 50. Logo, ISA = (0,40 × 90) + (0,25 × 50) + (0,20 × 60) + (0,15 × 50) = **68**. Os componentes são calculados sem arredondamento intermediário; o resultado é exibido com duas casas decimais.

### 4.6 Aplicação à base da Sprint 1

O [histórico simulado](dados/historico.csv) tem uma linha por ativo e mês. Para reproduzir a série da seção 7, o protótipo usa o mês de calendário como período, lê D de `disponibilidade_pct`, aplica os limites de A e F às contagens de `alarmes` e `falhas` e calcula o atraso da preventiva como `max(0, dias_desde_preventiva - 182)`, conforme a periodicidade semestral da seção 3.4. O histórico já traz os totais mensais, e a validação de cobertura da seção 4.3 se aplica à proposta com dados de operação.

| Ativo em nov/2026 | Disponibilidade | Alarmes | Falhas | Dias desde a preventiva | D | A | F | M | ISA | Condição |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `CFTV-001` | 100,0% | 2 | 0 | 50 | 100,0 | 80 | 100 | 100 | **95,00** | Normal |
| `SAT-002` | 93,3% | 18 | 4 | 73 | 93,3 | 0 | 20 | 100 | **56,32** | Atenção |
| `PMV-002` | 44,7% | 23 | 7 | 616 | 44,7 | 0 | 0 | 0 | **17,88** | Crítica |

Para o `SAT-002`, os 18 alarmes atingem o limite de A, as quatro falhas dão F = 20 e a preventiva ainda está em dia. O resultado é 0,40 × 93,3 + 0,25 × 0 + 0,20 × 20 + 0,15 × 100 = **56,32**.

### 4.7 Interpretação e decisão

| ISA sem arredondamento | Condição | Ação inicial sugerida |
| --- | --- | --- |
| 80 a 100 | Normal | Monitorar e manter o plano preventivo. |
| 50 até menos de 80 | Atenção | Investigar causas e programar inspeção ou manutenção. |
| 0 até menos de 50 | Crítica | Encaminhar para avaliação prioritária pela operação e manutenção. |

Os intervalos são **provisórios**, devem ser aprovados pela equipe e calibrados com histórico e impacto operacional. A classificação usa o valor sem arredondamento, evitando que um ISA de 79,995 seja exibido como 80,00 e tratado incorretamente como normal. O painel deve mostrar a classe calculada e o valor exibido.

A criticidade do local e do serviço deve ser avaliada separadamente: um ativo de maior impacto pode ter prioridade superior mesmo com ISA mais alto. Além disso, uma falha funcional em aberto ou um alarme grave de segurança gera atendimento prioritário, independentemente do ISA e mesmo quando os dados são insuficientes para calculá-lo (regra 1 da seção 6.6). As regras e os prazos definitivos dependem da validação com a operação; o sistema apoia a decisão humana, não a substitui.

### 4.8 Organização, consultas e processamento

Uma implementação inicial pode manter um dicionário de ativos por ID e listas de eventos e ordens relacionadas a esse ID; em uma base persistente, essas estruturas podem virar tabelas relacionadas. Novas leituras, alarmes e ordens são acrescentados ao histórico com data, origem e identificação, enquanto alterações no cadastro preservam quem alterou e quando.

- **Busca:** localizar um ativo pelo ID; filtrar por tipo, rodovia, km, condição ou período. Uma chave por ID facilita a consulta direta; filtros em listas simples podem percorrer os registros.
- **Ordenação:** a fila de manutenção segue a ordem única definida na seção 6.4 (ocorrência grave, ação, criticidade, tendência, ISA crescente e, no empate, o ID), o que mantém o resultado reproduzível. As demais listagens podem ser ordenadas por qualquer indicador.
- **Funções e condicionais:** uma função valida dados, outra calcula cada componente e uma terceira calcula e classifica o ISA. Condições verificam ocorrências graves e dados insuficientes antes da classificação normal.
- **Repetições:** percorrer os equipamentos e seus registros da janela para calcular os indicadores e gerar uma lista de resultados. Salvar data de cálculo, entradas, componentes, pesos e versão das regras permite auditoria e reprodução.

Fluxo lógico, sem exigir código funcional nesta sprint:

1. Selecionar o equipamento e os registros da janela de 30 dias.
2. Verificar se há ocorrência grave (falha funcional em aberto ou alarme grave de segurança). Se houver, encaminhar para atendimento prioritário; os passos seguintes continuam, para registro.
3. Validar cobertura, qualidade e disponibilidade dos dados. Se insuficientes, registrar a lacuna e não calcular o ISA.
4. Identificar alarmes e falhas distintos; verificar horas funcionais e preventiva pendente.
5. Calcular D, A, F e M, limitar as notas e aplicar a fórmula.
6. Classificar o valor sem arredondamento.
7. Guardar o resultado com suas entradas e apresentar condição, criticidade e recomendação para análise humana.

### 4.9 Limitações e próximos passos

- Ajustar limites, pesos e critérios por tipo de equipamento e impacto operacional, com especialistas e dados reais. Examinar se a contagem de alarmes representa ruído ou degradação efetiva.
- Testar casos de fronteira, registros duplicados, períodos sobrepostos, dados ausentes, falha atual com média alta e histórico sem preventiva cadastrada. Verificar se a ação proposta faz sentido.
- Comparar o indicador com inspeções e falhas posteriores, acompanhando falsos alertas e falhas não sinalizadas. Sem essa validação, o modelo é exploratório.
- Uma evolução preditiva poderia analisar a tendência histórica do ISA ou treinar modelos com ocorrências conhecidas. Para isso, são necessários dados de qualidade e avaliação das previsões; o ISA atual é descritivo, não uma previsão validada. [FHWA-HRT-24-091](https://highways.dot.gov/sites/fhwa.dot.gov/files/FHWA-HRT-24-091.pdf)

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

### 6.1 Objetivo

O CMA combinará o Índice de Saúde do Ativo (ISA) com a criticidade operacional para recomendar ações de manutenção. O ISA representa a condição observada no período de avaliação da seção 4. A análise de tendência da seção 7 complementa esse resultado, mostrando se a condição está piorando.

Um ISA mais alto não deve, sozinho, garantir menor prioridade. A localização, o impacto de uma falha e a existência de alternativas também precisam ser considerados.

### 6.2 Faixas de condição do ISA

A classificação usa o valor do ISA **sem arredondamento**, seguindo os intervalos definidos na Frente 2:

| **Faixa do ISA** | **Condição** |
| --- | --- |
| 80 ≤ ISA ≤ 100 | Normal |
| 50 ≤ ISA &lt; 80 | Atenção |
| 0 ≤ ISA &lt; 50 | Crítica |

Portanto, ISA igual a 80 pertence à faixa Normal e ISA igual a 50 pertence à faixa Atenção.

### 6.3 Criticidade operacional

A criticidade é cadastrada separadamente do ISA. Ela considera o impacto da indisponibilidade no local e no serviço, além da existência de alternativas ou redundância. O tipo do equipamento, por si só, não define sua criticidade.

| **Nível** | **Critério proposto** |
| --- | --- |
| **Alta** | A indisponibilidade pode afetar diretamente a segurança ou um serviço operacional importante, sem alternativa imediata. |
| **Média** | A falha reduz a capacidade de monitoramento ou operação, mas existe alguma alternativa temporária. |
| **Baixa** | O impacto é localizado e limitado, ou há redundância que mantém o serviço disponível. |

Esses níveis são uma proposta inicial da equipe e precisam ser confirmados pela operação. Um CFTV em um trecho estratégico, por exemplo, pode ter criticidade diferente de outro instalado em uma área com cobertura redundante.

### 6.4 Matriz de diagnóstico e ação

| **Condição do ISA** | **Criticidade baixa** | **Criticidade média** | **Criticidade alta** |
| --- | --- | --- | --- |
| **Normal** — 80 ≤ ISA ≤ 100 | Monitorar | Monitorar | Monitorar e acompanhar antes dos demais ativos normais |
| **Atenção** — 50 ≤ ISA &lt; 80 | Inspecionar | Programar manutenção | Programar manutenção com maior urgência |
| **Crítica** — 0 ≤ ISA &lt; 50 | Priorizar atendimento | Priorizar atendimento | Priorizar antes dos demais ativos críticos |

**Níveis de ação.** Da mais urgente para a menos urgente: (1) Priorizar atendimento, (2) Programar manutenção com maior urgência, (3) Programar manutenção, (4) Inspecionar e (5) Monitorar. As expressões "antes dos demais" da matriz não criam níveis novos: elas são o efeito do critério de criticidade na ordem abaixo.

**Como a tendência entra.** O alerta da seção 7.4 só pode aumentar a urgência, nunca diminuir:

- "programar manutenção antes do limite" leva a ação, no mínimo, ao nível 3;
- "variação alta" leva a ação, no mínimo, ao nível 4;
- "risco iminente" sobe a ação um nível (de Inspecionar para Programar manutenção, por exemplo), até o limite do nível 1.

**Ordem da fila.** Os critérios são aplicados nesta sequência, e cada um só é usado para desempatar o anterior:

| Ordem | Critério | Quem vai primeiro |
| --- | --- | --- |
| 1 | Ocorrência grave | ativo com falha funcional em aberto ou alarme grave de segurança |
| 2 | Ação | o nível mais urgente, já com o efeito da tendência |
| 3 | Criticidade | alta, depois média, depois baixa |
| 4 | Tendência | quem tem o menor tempo estimado até o limiar de 50; ativos sem estimativa ficam depois |
| 5 | ISA | o menor valor, sem arredondamento |
| 6 | Identificador | ordem alfabética, só para o resultado ser reproduzível |

A criticidade vem antes da tendência porque o impacto de perder o equipamento pesa mais que a diferença de alguns meses na estimativa. É uma escolha da equipe, a confirmar com a operação.

A regra está em [`analise/fila.py`](analise/fila.py). Aplicada à base em novembro de 2026, ela produz a fila mostrada no painel da seção 8.2:

| # | Ativo | Condição | Criticidade | Meses até 50 | Ação |
| --- | --- | --- | --- | --- | --- |
| 1 | `PMV-002` | Crítica | alta | já abaixo | Priorizar atendimento (falha em aberto) |
| 2 | `CBX-001` | Atenção | alta | 7,6 | Programar manutenção com maior urgência |
| 3 | `CFTV-002` | Atenção | alta | 10,1 | Programar manutenção com maior urgência |
| 4 | `SCA-002` | Atenção | média | 8,4 | Programar manutenção |
| 5 | `CFTV-004` | Atenção | média | — | Programar manutenção |
| 6 | `PMV-003` | Atenção | média | — | Programar manutenção |
| 7 | `CFTV-005` | Atenção | média | — | Programar manutenção |
| 8 | `SAT-002` | Atenção | baixa | 5,1 | Programar manutenção |
| 9 | `CBX-002` | Atenção | baixa | — | Inspecionar |

O `SAT-002` mostra os dois efeitos: pela matriz (Atenção com criticidade baixa) a ação seria Inspecionar, e o alerta de tendência a eleva para Programar manutenção; mesmo sendo o que chega antes a 50, ele fica depois dos ativos de criticidade média com a mesma ação. Os nove ativos restantes ficam em Monitorar.

### 6.5 Ações recomendadas

| **Ação** | **Aplicação proposta** |
| --- | --- |
| **Monitorar** | Acompanhar alarmes e atualizar o ISA semanalmente na proposta operacional. A simulação usa os pontos mensais do histórico. |
| **Inspecionar** | Solicitar verificação técnica para investigar a causa da queda do ISA ou confirmar a condição dos registros. |
| **Programar manutenção** | Planejar a intervenção considerando a criticidade, o histórico do equipamento e a tendência do ISA. |
| **Priorizar atendimento** | Encaminhar o equipamento para avaliação prioritária da operação e da manutenção. |

Esta proposta não define prazos fixos de atendimento. Eles dependem das regras operacionais que vierem a ser validadas com a Motiva.

### 6.6 Regras complementares

O sistema aplicará as regras nesta ordem:

1. **Verificar ocorrências graves.** Uma falha funcional confirmada em aberto ou um alarme grave relacionado à segurança gera atendimento prioritário, mesmo com ISA alto ou dados insuficientes. Por isso essa verificação vem antes de qualquer cálculo.
2. **Verificar a qualidade dos dados.** Se o ISA não puder ser calculado por falta de cobertura ou confiabilidade, o CMA exibirá “dados insuficientes”. A ausência de registro não será interpretada como funcionamento normal.
3. **Classificar o ISA** sem arredondamento, usando as faixas definidas na Frente 2.
4. **Combinar a condição com a criticidade** usando a matriz.
5. **Consultar a tendência do ISA.** Se a regressão indicar que o equipamento se aproxima da faixa Crítica, a ação é elevada conforme a seção 6.4. A tendência complementa a decisão, mas não substitui a avaliação operacional nem o tratamento de ocorrências graves.

Os alarmes devem ser avaliados por sua relevância e relação com a condição do ativo. A quantidade de alarmes, isoladamente, não define a prioridade.

### 6.7 Exemplos didáticos

Os valores de ISA abaixo são os dos exemplos didáticos da seção 4.5 (`CFTV-01`, `PMV-02` e `SCA-03`), que não são ativos da base: o `PMV-02`, por exemplo, não é o `PMV-002` da seção 6.8. As criticidades são hipóteses para demonstrar a matriz; devem ser confirmadas conforme o local e as alternativas existentes.

| **Equipamento** | **ISA** | **Criticidade assumida** | **Condição** | **Ação recomendada** |
| --- | --- | --- | --- | --- |
| **CFTV-01** | 96,83 | Alta | Normal | **Monitorar.** O ISA está na faixa Normal. Por ter alta criticidade, o equipamento fica à frente de outros ativos normais na fila de acompanhamento. |
| **PMV-02** | 68,00 | Alta | Atenção | **Programar manutenção com maior urgência.** A matriz indica o planejamento da intervenção pela combinação de Atenção e criticidade alta. |
| **SCA-03** | 22,50 | Baixa | Crítica | **Priorizar atendimento.** O ISA está na faixa Crítica. O caso deve ser encaminhado para avaliação prioritária, embora fique atrás de ativos críticos com maior impacto operacional. |

### 6.8 Aplicação à base da Sprint 1

Os exemplos abaixo usam o ISA de novembro de 2026 e a criticidade do [cadastro simulado](dados/ativos.csv).

| Ativo | ISA | Criticidade | Condição | Ação recomendada |
| --- | --- | --- | --- | --- |
| `CFTV-001` | 95,00 | Alta | Normal | **Monitorar** e acompanhar antes dos ativos normais de menor criticidade. |
| `CFTV-002` | 55,96 | Alta | Atenção | **Programar manutenção com maior urgência.** A regressão estima cerca de 10,1 meses até o limite de 50 (seção 7.6). |
| `PMV-002` | 17,88 | Alta | Crítica | **Priorizar atendimento.** O ativo está fora de operação e tem uma falha em aberto. |

### 6.9 Registro e revisão das decisões

Para tornar cada recomendação rastreável, o CMA deve registrar o ISA sem arredondamento, a faixa atribuída, a criticidade cadastrada, os alarmes considerados, a tendência disponível, a ação recomendada e a data da análise. Esses dados permitem explicar e revisar as decisões quando houver novas leituras ou ocorrências.

Os limites do ISA seguem a proposta da Frente 2. A matriz e os níveis de criticidade são propostas da equipe, não regras oficiais da Motiva. Eles deverão ser revisados com dados reais e com a operação antes de serem adotados como critérios definitivos.

## 7. Tendência e previsão (opção 3B)

### 7.1 Objetivo

O índice de saúde da seção 4 mostra como cada equipamento está em um mês. Ele não mostra para onde o equipamento está indo. A seção 3.4 já mostrou por que isso importa: no começo do ano os ativos em degradação são quase iguais aos normais, e só a evolução ao longo dos meses revela o problema. Esta seção mede essa evolução com **regressão linear simples** e estima o tempo até o índice chegar ao limiar de 50.

A FHWA separa a análise descritiva, que descreve condições atuais e tendências, da análise preditiva, que usa modelos matemáticos para fazer afirmações sobre o estado futuro de um sistema. Um dos exemplos de pergunta preditiva dados no relatório é quais dispositivos podem falhar nos próximos três meses [[1]](https://highways.dot.gov/sites/fhwa.dot.gov/files/FHWA-HRT-24-091.pdf). O índice da seção 4 é descritivo. A tendência é o primeiro passo do CMA em direção ao preditivo.

### 7.2 Dados usados

A análise não precisa de dados novos. Ela usa o `historico.csv` e calcula o índice de cada equipamento em cada um dos 12 meses (dezembro de 2025 a novembro de 2026), com a fórmula da seção 4:

$$
ISA = 0{,}40D + 0{,}25A + 0{,}20F + 0{,}15M
$$

| Componente | Coluna do histórico | Regra |
|---|---|---|
| D, disponibilidade | `disponibilidade_pct` | usada diretamente |
| A, alarmes | `alarmes` | 100 × (1 − mín(alarmes ÷ 10; 1)) |
| F, falhas | `falhas` | 100 × (1 − mín(falhas ÷ 5; 1)) |
| M, preventiva | `dias_desde_preventiva` | atraso = dias desde a preventiva − 182, nunca negativo (preventiva semestral, seção 3.4); 100 × (1 − mín(atraso ÷ 30; 1)) |

Exemplo para o `SAT-002` em novembro de 2026: disponibilidade de 93,3%, 18 alarmes, 4 falhas e 73 dias desde a preventiva (sem atraso). Assim, D = 93,3, A = 0, F = 20 e M = 100, e o ISA = 0,40 × 93,3 + 0,25 × 0 + 0,20 × 20 + 0,15 × 100 = **56,32**.

O mês de calendário é uma aproximação da janela móvel de 30 dias da seção 4.2, e não um equivalente: os meses têm de 28 a 31 dias, a janela não desliza e os alarmes entram como contagem bruta, sem a deduplicação nem o filtro de relevância previstos na seção 4.3. A seção 4.6 descreve essa adaptação.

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

A reta cruza um limite $L$ no mês $t_L = (L - a) \div b$. Subtraindo o mês atual (11), temos quantos meses faltam. O limiar usado é **50**. Um ISA igual a 50 ainda está em Atenção (seção 6.2); a condição Crítica começa abaixo desse valor. Por isso o resultado é chamado de tempo estimado até o limiar de 50.

### 7.4 Regras de interpretação

O histórico mensal tem bastante ruído. Uma falha a mais em um mês tira 4 pontos do índice (0,20 × 20) enquanto o mês tiver até cinco falhas; a partir daí o componente F já está em zero. Os alarmes também variam bastante de um mês para outro. Por isso as regras foram calibradas para não confundir esse ruído com degradação. Elas são aplicadas nesta ordem:

| Ordem | Condição | Resultado |
|---|---|---|
| 1 | menos de 6 meses de histórico | sem previsão |
| 2 | ISA atual abaixo de 50 | já crítico: vale a regra da seção 6 |
| 3 | $s_e$ maior que 7 pontos | **variação alta**: os meses oscilam demais para uma reta; inspecionar |
| 4 | $b$ maior que −1 ponto/mês | **estável** |
| 5 | $R^2$ menor que 0,30 | queda sem padrão claro: acompanhar |
| 6 | reta cruza 50 em até 3 meses | **risco iminente**: sobe um nível de ação (seção 6.4) |
| 7 | reta cruza 50 em até 12 meses | **programar manutenção antes do limite** |
| 8 | cruza 50 depois de 12 meses | acompanhar |

Quando há projeção, a confiança é alta com $R^2$ a partir de 0,50 e média entre 0,30 e 0,50. Essas classes são um critério interno da proposta para dizer o quanto a reta acompanha os pontos; não são probabilidade de falha nem intervalo de previsão. Uma queda de −3 pontos/mês ou mais é chamada de degradação acelerada.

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

O `SAT-002` está em Atenção e, sem intervenção, deve chegar ao limiar de 50 em cerca de cinco meses. O alerta é **programar manutenção antes do limite**. Os componentes de novembro mostram a causa: disponibilidade ainda alta (93,3), mas alarmes no máximo (A = 0) e quatro falhas no mês (F = 20).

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

**Comparação com o gabarito.** Nenhum dos dez equipamentos normais recebe alerta de tendência. Quatro dos cinco em degradação (`SAT-002`, `CBX-001`, `SCA-002` e `CFTV-002`) são apontados enquanto ainda estão acima de 50, entre 5 e 10 meses antes de cruzarem o limite. Dos três ativos do cenário crítico, só o `PMV-002` está na condição Crítica ("já crítico"); o `CFTV-004` e o `CBX-002` estão em Atenção e recebem "variação alta". Cenário simulado e condição do ISA são coisas diferentes (seção 3.2).

**O caso da seção 3.4.** O `CFTV-005` (174 alarmes no ano e nenhuma falha) fica em Atenção pelo índice, porque os alarmes zeram a nota A. Mas a reta é praticamente plana: não há degradação. Já o `CFTV-002`, com menos alarmes, perde 1,55 ponto por mês e deve cruzar 50 em cerca de 10 meses. A tendência coloca os dois na ordem certa, que um indicador baseado só em alarmes inverteria.

**O que a regressão não pegou.** O `PMV-003` está em degradação, mas a queda dele é lenta e irregular ($b = -0{,}66$, $R^2 = 0{,}18$) e não passa pelo filtro de −1 ponto/mês. Ele não fica sem atenção, porque o índice já o coloca na condição Atenção e as regras da seção 6 tratam disso. A tendência complementa o índice; não o substitui.

**Um cuidado com o último mês.** O `CFTV-002` fechou novembro com ISA 56,0, bem abaixo do valor da reta naquele mês (65,6), porque teve 4 falhas. A reta suaviza meses isolados, o que evita alarmes falsos, mas também demora a reagir a uma piora brusca. Por isso o painel mostra os pontos reais junto com a reta, e os alarmes em tempo real continuam necessários.

### 7.7 Como executar e testar

```bash
python3 analise/tendencia.py                    # tabela da seção 7.6 e analise/tendencia.csv
python3 analise/fila.py                         # fila de manutenção da seção 6.4
python3 -m unittest discover -s analise         # 13 testes
python3 docs/gerar_graficos.py                  # figuras das seções 7 e 8 (requer matplotlib)
```

O cálculo usa apenas a biblioteca padrão do Python, como definido no plano da seção 10, e a regressão é feita pela fórmula, sem biblioteca pronta. Os testes conferem:

- a regressão numa reta conhecida;
- o índice nos três exemplos da seção 4 (96,83; 68,00; 22,50);
- a classificação sem arredondamento (79,995 é Atenção);
- o resultado contra o gabarito da base: normais sem alerta, os quatro em degradação apontados e o `PMV-002` crítico;
- os números do exemplo do `SAT-002`;
- a matriz, o efeito da tendência e a ordem da fila da seção 6.4 (`analise/test_fila.py`).

O matplotlib é usado só para desenhar as figuras deste documento.

### 7.8 Limitações

- **A degradação foi simulada em linha reta** (seção 3.4), o que favorece a regressão linear. Equipamentos reais podem se desgastar devagar e depois piorar de uma vez. Se, com dados reais, os resíduos mostrarem uma curva, vale testar um modelo exponencial e compará-lo com a reta.
- **Uma manutenção corretiva grande deveria reiniciar a série**, porque o equipamento volta a outro patamar. Como na base as corretivas são reparos pontuais, usamos os 12 meses inteiros. Na Sprint 2, a série deve passar a começar após uma substituição ou reforma.
- **Falhas súbitas** (raio, colisão, vandalismo) não deixam tendência. Para elas, o que vale são os alarmes e o estado operacional.
- **A previsão depende da qualidade dos dados.** A FHWA cita exatidão, completude, confiabilidade, relevância e atualidade como requisitos [[1]](https://highways.dot.gov/sites/fhwa.dot.gov/files/FHWA-HRT-24-091.pdf).

## 8. Painel operacional

### 8.1 O que o painel precisa responder

O painel foi pensado para o gestor de manutenção responder, numa tela só, a quatro perguntas: o que está ruim agora, o que vai piorar nos próximos meses, onde estão esses equipamentos e o que fazer primeiro.

A FHWA observa que os equipamentos de sistemas inteligentes de transporte normalmente não têm uma métrica de desempenho formalmente estabelecida. A saúde deles costuma ser acompanhada por condição, disponibilidade, confiabilidade, tempo médio entre falhas (MTBF) e tempo médio de reparo (MTTR) [[4]](https://ops.fhwa.dot.gov/publications/fhwahop20025/fhwahop20025.pdf). Por isso o painel mostra o índice junto com os componentes que o formam, e não só o número final.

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
- **Criticidade separada da condição.** No mapa, a condição define a cor e o símbolo, e a criticidade define o tamanho do marcador. Seguindo a seção 3.2, um ativo pode estar na condição Normal e ter criticidade alta, ou estar na condição Crítica e ter criticidade baixa.
- **Mapa.** Usa as coordenadas do cadastro, que são aproximadas (seção 3.1). Na Sprint 2 ele vira um mapa interativo sobre a base cartográfica. É o tipo de visualização que a FHWA documenta em agências de transporte: mapas de pontos em SIG com ícones de status por cor e informações de ordem de serviço [[4]](https://ops.fhwa.dot.gov/publications/fhwahop20025/fhwahop20025.pdf).
- **Fila.** A ordem e as ações da imagem são calculadas pela regra única da seção 6.4 (`analise/fila.py`): ocorrência grave, ação, criticidade, tempo estimado até 50 e ISA. A tendência entra em dois pontos: eleva a ação quando há alerta e, entre ativos com a mesma ação e a mesma criticidade, põe na frente quem chega antes a 50. Como esperado pelo gabarito (seção 10), o `PMV-002` aparece no topo.

### 8.4 Implementação na Sprint 2

O painel corresponde às etapas 5 e 7 do plano da seção 10. As ferramentas escolhidas são:

| Necessidade | Ferramenta | Motivo |
|---|---|---|
| Cálculo do índice e da tendência | `analise/tendencia.py` (biblioteca padrão) | já existe e está testado |
| Interface do painel | Streamlit | monta a tela em Python, com filtros prontos, sem front-end separado |
| Gráficos interativos | Plotly | passar o mouse sobre um mês mostra o valor e os componentes |
| Mapa interativo | Folium | marcadores sobre o mapa real, com as informações do ativo ao clicar |

O matplotlib, usado nas figuras deste documento, não entra no painel interativo.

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
| 5 | Regressão linear do índice e tempo estimado até o limiar de 50: já adiantada na Sprint 1 (`analise/tendencia.py`); falta ligá-la à leitura validada e reiniciar a série após reforma (seção 7.8) | 3 | Julio |
| 6 | Fila de manutenção ordenada por prioridade: regra já escrita em `analise/fila.py`; falta tratar alarmes graves e dados insuficientes | 4 e 5 | Nicolas |
| 7 | Painel: tendência, comparação dos índices e mapa | 3 a 6 | Julio e Jessica |
| 8 | Testes com os três cenários e documentação | todos | Jessica e Matheus |

**Tecnologias escolhidas.**

| Uso | Tecnologia | Motivo |
|---|---|---|
| Leitura dos dados, índice, regras, regressão e fila | Python 3, só com a biblioteca padrão | a regressão é feita pela fórmula, sem biblioteca pronta, para que a equipe saiba explicar cada passo da conta |
| Armazenamento | arquivos CSV | suficientes para 18 ativos e abertos em qualquer planilha |
| Testes | `unittest` | já vem com o Python |
| Interface do painel | Streamlit | monta a tela em Python, com filtros prontos |
| Gráficos e mapa | Plotly e Folium | interativos, como descrito na seção 8.4 |

**Como saber se funcionou.** A coluna `cenario_simulado` serve de gabarito. Um ativo em degradação conta como detectado quando, com o ISA ainda em 50 ou mais, ele está na condição Atenção ou recebe um alerta de tendência. A tabela separa o que a versão da Sprint 1 já mede (seção 7.6) do que falta alcançar.

| Critério | Resultado na Sprint 1 | Meta da Sprint 2 |
|---|---|---|
| Nenhum dos 10 ativos do cenário normal recebe alerta de tendência nem chega à condição Crítica | cumprido: 10 de 10 | manter |
| Os 10 ativos do cenário normal ficam na condição Normal | 9 de 10: o `CFTV-005` fica em Atenção porque os 23 alarmes do mês zeram a nota A, embora não tenha falhas | 10 de 10, contando só alarmes relevantes e deduplicados, como prevê a seção 4.3 |
| Os 5 ativos em degradação são detectados antes de chegar a 50 | 5 de 5 em Atenção; 4 de 5 com alerta de tendência (o `PMV-003` cai devagar demais para o filtro de −1 ponto/mês) | manter os 5 detectados e avaliar se o filtro de inclinação deve mudar por tipo de equipamento |
| O `PMV-002` (falha em aberto, criticidade alta) aparece no topo da fila | cumprido | manter, e testar o caso de falha em aberto com ISA alto |

## Estrutura do repositório

```
dados/
  gerar_base.py        gera os três arquivos abaixo
  ativos.csv
  ocorrencias.csv
  historico.csv
analise/
  tendencia.py         ISA mensal, regressão e alerta de tendência (seção 7)
  tendencia.csv        resultado por equipamento
  fila.py              ação recomendada e ordem da fila (seção 6.4)
  test_tendencia.py
  test_fila.py
docs/
  gerar_diagrama.py    desenha o diagrama da arquitetura
  arquitetura-cma.png
  arquitetura-cma.svg
  gerar_graficos.py    desenha as figuras das seções 7 e 8
  tendencia-isa.png
  painel-cma.png
```

## Referências

Os números entre colchetes no texto remetem a esta lista. Nas seções 4 e 7 a 9, os relatórios da FHWA também aparecem com link direto pelo código.

1. SHAH, V.; PECHEUX, B.; KRAEMER, S.; LEDBETTER, G. **Predictive Analytics for Traffic Management Systems**. Washington, DC: Federal Highway Administration, 2024. (FHWA-HRT-24-091). Disponível em: https://highways.dot.gov/sites/fhwa.dot.gov/files/FHWA-HRT-24-091.pdf. Acesso em: 1 dez. 2026.

2. NIST/SEMATECH. **e-Handbook of Statistical Methods**: 4.1.4.1 Linear Least Squares Regression. Gaithersburg: National Institute of Standards and Technology. Disponível em: https://itl.nist.gov/div898/handbook/pmd/section1/pmd141.htm. Acesso em: 1 dez. 2026.

3. MATHWORKS. **linearDegradationModel**: Predictive Maintenance Toolbox. Natick: The MathWorks. Disponível em: https://www.mathworks.com/help/predmaint/ref/lineardegradationmodel.html. Acesso em: 1 dez. 2026.

4. BIRRIEL, E.; LUKASIK, D.; CLEARY, C.; CLARK, T.; MALONE, T. **Performance Measures and Health Index of Intelligent Transportation Systems Assets**. Washington, DC: Federal Highway Administration, 2022. (FHWA-HOP-20-025). Disponível em: https://ops.fhwa.dot.gov/publications/fhwahop20025/fhwahop20025.pdf. Acesso em: 1 dez. 2026.

5. FEDERAL HIGHWAY ADMINISTRATION. **Inventorying, Documenting, and Configuring Traffic Management System Assets and Resources**. Washington, DC: Federal Highway Administration. (FHWA-HRT-25-031). Disponível em: https://highways.dot.gov/sites/fhwa.dot.gov/files/FHWA-HRT-25-031.pdf. Acesso em: 1 dez. 2026.

6. FEDERAL HIGHWAY ADMINISTRATION. **Guidelines for Transportation Management Systems Maintenance Concept and Plans**. Washington, DC: Federal Highway Administration, 2002. (FHWA-OP-04-011). Disponível em: https://ops.fhwa.dot.gov/docs/TMSMaintCptandPlans/toc.htm. Acesso em: 1 dez. 2026.

7. MOTIVA. **Sobre a Motiva** e **Rodovias**. Disponível em: https://www.motiva.com.br/motiva/sobre-a-motiva/ e https://rodovias.motiva.com.br/. Acesso em: 1 dez. 2026.

8. FIAP. **Enterprise Challenge 2026 — Motiva + FIAP: Sprint 1**. Enunciado da atividade da Fase 4, portal FIAP ON, 2026.

### Pesquisas da equipe

Documentos de trabalho no Notion da equipe, de onde saíram as seções 1, 2, 4 e 6:

- [Frente 1 · Opção A — análise de equipamentos rodoviários](https://app.notion.com/p/424fe3a02e69802e8892fce6401d7c5e) (Jessica).
- [Frente 2 · Opção C — modelagem do índice de saúde](https://app.notion.com/p/424fe3a02e6980939768ed6d26fee997) (Guilherme).
- [Frente 3 · Opção A — regras de diagnóstico e priorização](https://app.notion.com/p/424fe3a02e6980689b7de6f564052fac) (Nicolas).
