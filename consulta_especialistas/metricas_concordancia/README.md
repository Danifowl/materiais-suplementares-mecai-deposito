# Concordância entre os especialistas e comparação com as classes de referência

Cinco profissionais avaliaram individualmente as [mesmas dez rotinas](../selecao_amostra/README.md), duas por classe e uma por aplicação. Cada participante desconhecia as classes de referência e as respostas dos demais.

Das 48 avaliações válidas, 13 coincidiram com a classe de referência (27,08%). Para saber quanto os profissionais concordaram **entre si**, calculamos o alfa ordinal de Krippendorff (0,076). Nesse cálculo, apenas os profissionais entram como avaliadores.

As comparações por perfil e as análises de sensibilidade foram definidas após a coleta. Os resultados descrevem os casos selecionados para a consulta exploratória dos Capítulos 4 e 5.

## Verificar os resultados publicados

Em um ambiente virtual com Python 3.12, execute nesta pasta os comandos abaixo.

```bash
python -m pip install -r requirements.txt
python verificar.py
python -m unittest -v
python metricas.py --saida saida_demo
```

- [verificar.py](verificar.py) recalcula os percentuais e as distâncias médias a partir das contagens publicadas. Também calcula os coeficientes alfa a partir das matrizes de coincidências e compara as contagens com [distancias_por_classe.csv](../distancias_por_classe.csv), quando disponível.
- Os testes verificam os cálculos, a escala, o tratamento das respostas ausentes e os exemplos.
- [metricas.py](metricas.py) gera quatro CSVs com dados fictícios e semente 20261213. Para repetir a demonstração, escolha outra pasta de saída. Os resultados do estudo estão na pasta [resultados](resultados/).

A conferência das respostas individuais exige acesso autorizado aos formulários originais. Esta pasta contém apenas dados agregados da pesquisa e exemplos fictícios.

## Critérios de consolidação

Cada uma das dez rotinas podia receber cinco avaliações. A tabela resume como foram tratados os casos que exigiram conferência.

| Caso | Decisão |
|---|---|
| AM-05 | Um participante justificou a impossibilidade de avaliar a rotina e outro deixou a resposta em branco. Os dois registros ficaram sem grau. Os zeros informados pelos demais participantes foram mantidos. |
| AM-07 | Após a coleta, R4 confirmou que pretendia atribuir o grau máximo da escala. O valor 5 foi corrigido para 4 apenas nesse registro. |
| AM-06 | R5 registrou 3 no campo numérico e mencionou 4 na justificativa. Para evitar influenciar o julgamento, a pesquisadora manteve o valor 3 sem solicitar nova avaliação. Os outros cenários aparecem na análise de sensibilidade. |

O preenchimento do tempo era opcional. A análise dos [tempos por grau](../tempos_por_grau.csv) considera os 29 registros com essa informação. A falta de tempo informado não excluiu avaliações válidas.

## Comparação com a referência

Em [referencia.csv](resultados/referencia.csv), cada avaliação é comparada à classe da rotina. Se o grau atribuído for menor, igual ou maior que a referência, a avaliação entra em `abaixo`, `igual` ou `acima`, respectivamente.

As colunas `n0` a `n4` contam as diferenças absolutas de zero a quatro níveis. Para cada grupo de N avaliações válidas, os indicadores são calculados da seguinte forma.

| Indicador | Cálculo |
|---|---|
| Coincidência exata | 100 × n0 / N |
| Diferença de até um nível, incluindo as coincidências | 100 × (n0 + n1) / N |
| Diferença de dois níveis ou mais | 100 × (n2 + n3 + n4) / N |
| Erro absoluto médio (MAE) | (n1 + 2 × n2 + 3 × n3 + 4 × n4) / N |

As linhas por classe e por perfil agrupam as mesmas 48 avaliações de duas formas. Os percentuais gerais usam as 48 avaliações diretamente.

| Recorte | N | Exata | Até 1 | 2 ou mais | MAE |
|---|---:|---:|---:|---:|---:|
| Geral | 48 | 27,08% | 64,58% | 35,42% | 1,229 |
| Classe 0 | 10 | 60% | 70% | 30% | 0,800 |
| Classe 1 | 10 | 30% | 70% | 30% | 1,100 |
| Classe 2 | 10 | 10% | 70% | 30% | 1,200 |
| Classe 3 | 10 | 20% | 80% | 20% | 1,000 |
| Classe 4 | 8 | 12,50% | 25% | 75% | 2,250 |
| PCP | 20 | 30% | 75% | 25% | 1,100 |
| Desenvolvimento COBOL | 18 | 11,11% | 50% | 50% | 1,444 |
| JCL e agendamento | 10 | 50% | 70% | 30% | 1,100 |

Houve 13 coincidências exatas e 18 diferenças de um nível. Outras 12 avaliações ficaram a dois níveis da referência, três a três níveis e duas a quatro níveis. A soma das distâncias foi 59. Assim, o MAE foi de 59/48, ou 1,229 nível da escala. A medida não estima o tempo necessário para analisar uma rotina.

## Concordância ordinal entre profissionais

O arquivo [alfa.csv](resultados/alfa.csv) apresenta o alfa ordinal por grupo de profissionais. Cada rotina é uma unidade de avaliação. A coluna `N` conta os graus usados no cálculo.

- **Rotinas disponíveis** incluem os casos com pelo menos dois graus no grupo analisado. A AM-05 recebeu três graus, mas nenhum dos dois desenvolvedores COBOL a classificou.
- **Rotinas comuns** são as nove avaliadas pelos cinco profissionais.

R5 participa do cálculo geral. Como foi o único participante de sua área, não há um par para calcular a concordância dentro desse perfil. Com duas rotinas por classe, a análise por classe ficou restrita à comparação com a referência.

| Recorte | Rotinas disponíveis | Alfa ordinal | Rotinas comuns | Alfa ordinal |
|---|---:|---:|---:|---:|
| Cinco profissionais | 10 | 0,076 | 9 | 0,133 |
| PCP (R1 e R2) | 10 | 0,038 | 9 | 0,254 |
| COBOL (R3 e R4) | 9 | 0,779 | 9 | 0,779 |

Em [pares.csv](resultados/pares.csv), `N` conta as rotinas avaliadas pelos dois integrantes de cada par. Entre as nove rotinas comuns, tanto o par de PCP quanto o de COBOL concordaram exatamente em três. Ao admitir até um nível de diferença, foram cinco coincidências para PCP e nove para COBOL.

A mudança no alfa de PCP ao excluir a AM-05 mostra como a composição da amostra afeta o coeficiente. A distribuição dos graus também varia de um grupo para outro. O alfa geral é calculado com os cinco profissionais. Comparar os pares não permite atribuir as diferenças à profissão ou avaliar o desempenho individual.

### Como recalcular o alfa ordinal

Cada bloco de cinco linhas de [coincidencias.csv](resultados/coincidencias.csv) forma uma matriz de coincidências observadas O. A linha identifica o primeiro grau e as colunas `g0` a `g4`, o segundo. A função `alfa` em [metricas.py](metricas.py) usa o procedimento abaixo.

1. Para uma rotina com m graus disponíveis, seja f(i) o número de avaliações com grau i. A contribuição para O(i,j) é `f(i) × [f(j) − I(i=j)] / (m−1)`, em que I vale 1 para graus iguais e 0 para graus diferentes. A contribuição total da rotina é m. As frações vêm dessa ponderação. Os graus ausentes ficam fora do cálculo.
2. Para cada grupo de avaliadores, n(i) é a soma da linha i e n é a soma da matriz. A coincidência esperada é `E(i,j) = n(i) × [n(j) − I(i=j)] / (n−1)`.
3. A posição t(i) corresponde à soma das frequências dos graus inferiores a i mais metade de n(i). O peso de discordância é `[t(i) − t(j)]²`. Assim, a distância ordinal depende da distribuição dos graus.
4. Para obter a discordância observada (Do), multiplique cada célula de O pelo peso correspondente, some os produtos e divida por n. Repita o cálculo com E para obter a discordância esperada (De). Quando De é positiva, o alfa é `1 − Do/De`.

Ao processar uma matriz de avaliações, o código compara esse cálculo com `krippendorff.alpha` na opção ordinal, com domínio de 0 a 4 e tolerância absoluta de 10⁻¹². O alfa permite reunir cinco avaliadores com respostas incompletas em uma medida. O kappa de Cohen exigiria dez comparações por pares e um critério adicional para resumi-las.

## Sensibilidade à decisão sobre a AM-06

A [análise de sensibilidade](resultados/sensibilidade.csv) altera apenas a avaliação de R5 para a AM-06 e mantém a classe de referência 3. A tabela mostra o efeito sobre o conjunto das avaliações.

| Cenário | Coincidência exata | MAE |
|---|---:|---:|
| Grau 3 registrado no formulário | 13/48 (27,08%) | 59/48 (1,229) |
| Exclusão da avaliação | 12/47 (25,53%) | 59/47 (1,255) |
| Hipótese de grau 4 | 12/48 (25,00%) | 60/48 (1,250) |

A exclusão retira uma coincidência. Na hipótese de grau 4, a mesma avaliação passa a apresentar um nível de diferença. O grau 4 foi usado apenas para verificar a sensibilidade da comparação com a referência.

## Uso com matriz local autorizada

Prepare fora do repositório um CSV numérico com cabeçalho `referencia,R1,R2,R3,R4,R5`, dez linhas na ordem AM-01 até AM-10, graus consolidados de 0 a 4 e NaN para ausência. A ordem dos perfis é fixa. O programa rejeita notas fora da escala. A entrada já deve conter as decisões de consolidação documentadas. Execute apenas em ambiente autorizado e mantenha entradas e saídas privadas fora do controle de versão.

```bash
python metricas.py --entrada /caminho/privado/matriz.csv --saida /caminho/privado/resultados_novos
```

Para repetir a análise da AM-06, use a função `sensibilidade(x, y, pasta)` do módulo `metricas` com a matriz da pesquisa. A matriz x tem cinco linhas de profissionais e dez colunas de rotinas. O vetor y contém as dez classes. A função cria um arquivo novo em uma pasta existente sem alterar a matriz.

## Referências

- Hayes, A. F. e Krippendorff, K. (2007). [Answering the Call for a Standard Reliability Measure for Coding Data](https://doi.org/10.1080/19312450709336664). Communication Methods and Measures, 1(1), 77–89.
- Krippendorff, K. (2011). [Computing Krippendorff’s Alpha-Reliability](https://www.asc.upenn.edu/sites/default/files/2021-03/Computing%20Krippendorff%27s%20Alpha-Reliability.pdf). University of Pennsylvania. Bibliografia atualizada em 2013.
