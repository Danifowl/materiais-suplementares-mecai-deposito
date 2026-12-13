# Consulta exploratória | Concordância e distâncias ordinais

Esta pasta complementa os resultados da consulta dos capítulos 4 e 5. A [seleção da amostra](../selecao_amostra/README.md) reuniu dez rotinas de dez aplicações, duas por classe do Modelo de Referência. Cinco profissionais avaliaram os mesmos casos individualmente, sem acesso aos rótulos ou às respostas dos colegas.

Há duas perguntas. A primeira compara cada grau profissional à classe de referência da rotina. A segunda examina a concordância dos profissionais entre si, sem incluir o Modelo de Referência como avaliador. Os recortes profissionais e as verificações de sensibilidade são análises exploratórias posteriores à coleta.

## Verificar os resultados publicados

Em um ambiente virtual com Python 3.12, execute nesta pasta os comandos abaixo.

```bash
python -m pip install -r requirements.txt
python verificar.py
python -m unittest -v
python metricas.py --saida saida_demo
```

O primeiro programa recalcula os percentuais e as distâncias médias pelas contagens e os alfas pelas matrizes de coincidências agregadas. Também confronta as contagens com [distancias_por_classe.csv](../distancias_por_classe.csv) quando esse arquivo está presente. Os testes conferem os agregados, o comportamento com ausências, a escala e a demonstração. O último comando gera quatro CSVs com dados inteiramente fictícios (semente 20261213). Escolha uma pasta nova a cada execução. Os resultados da demonstração diferem dos observados.

Não há formulários, nomes, identificadores corporativos, justificativas livres ou notas individuais no pacote. Os agregados permitem conferir os indicadores. A auditoria da atribuição de cada nota aos casos exige acesso autorizado aos registros originais.

## Critérios de consolidação

- Das 50 combinações entre profissional e rotina, 48 têm grau válido. Na AM-05 houve uma ausência justificada e uma devolutiva em branco para o caso. Ambas ficam sem grau. As notas zero explicitamente registradas permanecem válidas.
- A autora relata que, após a coleta, R4 confirmou ter pretendido atribuir o máximo da escala na AM-07. O valor original 5 foi corrigido para 4. Essa decisão se aplica apenas ao registro confirmado.
- Na AM-06, R5 registrou 3 no campo numérico e mencionou 4 na justificativa. Após a coleta, preservou-se o grau numérico sem solicitar nova avaliação. A sensibilidade altera somente esse registro.
- O tempo era opcional. Sua ausência não exclui uma nota. Os [tempos por grau](../tempos_por_grau.csv) são tratados separadamente.

## Comparação com a referência

Em [referencia.csv](resultados/referencia.csv), N conta avaliações válidas. Abaixo, igual e acima usam o sinal de grau profissional menos referência. n0 a n4 contam as distâncias absolutas de zero a quatro. A coincidência exata é 100 × n0/N. A tolerância de até um nível é cumulativa e corresponde a 100 × (n0+n1)/N. A divergência de dois ou mais níveis é 100 × (n2+n3+n4)/N. A distância média (MAE) é (n1+2n2+3n3+4n4)/N, em níveis da escala. As linhas por classe e por perfil são duas decomposições das mesmas avaliações. O total usa os 48 graus, sem média simples de percentuais dos recortes.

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

As contagens gerais são 13, 18, 12, 3 e 2. A soma das distâncias é 59. O MAE descreve posições na escala de referência, sem medir horas ou esforço efetivo.

## Concordância ordinal entre profissionais

[alfa.csv](resultados/alfa.csv) contém os coeficientes. A unidade é a rotina. Cada corte usa as frequências marginais próprias. Em disponíveis, cada rotina com pelo menos dois graus no recorte contribui para o cálculo. Em comuns, entram somente as nove rotinas avaliadas pelos cinco profissionais. N no arquivo indica quantos graus contribuíram. A AM-05 possui três graus e participa do cálculo geral principal. O par COBOL não avaliou essa rotina. R5 participa da medida geral. Seu perfil tem um único representante, o que impede estimar concordância interna. Com duas rotinas por classe, a análise por classe ficou restrita à comparação com a referência.

| Recorte | Rotinas disponíveis | Alfa ordinal | Rotinas comuns | Alfa ordinal |
|---|---:|---:|---:|---:|
| Cinco profissionais | 10 | 0,076 | 9 | 0,133 |
| PCP (R1 e R2) | 10 | 0,038 | 9 | 0,254 |
| COBOL (R3 e R4) | 9 | 0,779 | 9 | 0,779 |

Em [pares.csv](resultados/pares.csv), N conta rotinas avaliadas por ambos. As distâncias são calculadas entre os graus dos dois profissionais. Nas nove rotinas comuns, cada par coincidiu exatamente em três. Cinco comparações do par de PCP e nove do par COBOL ficaram até um nível de distância. A mudança no alfa de PCP mostra a sensibilidade à composição da amostra. As marginais também mudam com o recorte. Os coeficientes não devem ser interpretados como ranking profissional, precisão em relação à referência ou efeito causal da ocupação. O alfa geral não é uma média dos alfas dos pares.

### Cálculo auditável

Cada bloco de cinco linhas de [coincidencias.csv](resultados/coincidencias.csv) é uma matriz O de coincidências ordenadas. As linhas indicam o primeiro grau e g0 a g4, o segundo. Para uma rotina com m graus disponíveis e frequência f de cada categoria, soma-se f(i) × [f(j) − 1(i=j)] / (m−1) à célula O(i,j). O peso total da rotina é m. Por isso podem ocorrer frações. Ausências não recebem imputação.

Se n(i) é a soma da linha i e n a soma da matriz, a coincidência esperada é E(i,j) = n(i) × [n(j) − 1(i=j)] / (n−1). Para a distância ordinal, calcula-se t(i) como a soma das frequências marginais das categorias inferiores a i mais metade de n(i). O peso de discordância é [t(i)−t(j)]². Essa distância depende das frequências dos graus. Aplicar diretamente (i−j)² corresponderia a outra métrica.

Do e De são as somas dos produtos dos pesos pelas células de O e E, respectivamente, divididas por n. O alfa é 1 − Do/De, definido aqui para De positivo. A implementação direta é conferida com krippendorff.alpha na opção ordinal, domínio 0 a 4 e tolerância absoluta de 10⁻¹². O alfa permite reunir os cinco avaliadores com dados incompletos. Um conjunto de kappas de Cohen exigiria dez comparações por pares e outro critério para resumi-las.

## Sensibilidade à decisão sobre a AM-06

[sensibilidade.csv](resultados/sensibilidade.csv) mantém a referência 3 e compara o grau principal 3, a exclusão da resposta e a hipótese de grau 4. Na exclusão, subtrai-se uma coincidência. Na hipótese de grau 4, uma coincidência passa para a distância 1. O MAE geral passa de 59/48 para 59/47 ou 60/48. Essa tabela trata apenas da comparação com a referência. O valor 4 é hipotético.

## Uso com matriz local autorizada

Prepare fora do repositório um CSV numérico com cabeçalho referencia,R1,R2,R3,R4,R5, dez linhas na ordem AM-01 até AM-10, graus consolidados de 0 a 4 e NaN para ausência. A ordem dos perfis é fixa. O programa rejeita notas fora da escala. A entrada já deve conter as decisões de consolidação documentadas. Execute apenas em ambiente autorizado e mantenha entradas e saídas privadas fora do controle de versão.

```bash
python metricas.py --entrada /caminho/privado/matriz.csv --saida /caminho/privado/resultados_novos
```

Para a sensibilidade histórica, use a função sensibilidade(x, y, pasta) do módulo metricas em ambiente autorizado. A matriz x tem cinco linhas de profissionais e dez colunas de rotinas. O vetor y contém as dez classes. A função cria um arquivo novo em uma pasta existente sem alterar a matriz.

## Referências

- Hayes, A. F. e Krippendorff, K. (2007). [Answering the Call for a Standard Reliability Measure for Coding Data](https://doi.org/10.1080/19312450709336664). Communication Methods and Measures, 1(1), 77–89.
- Krippendorff, K. (2011). [Computing Krippendorff’s Alpha-Reliability](https://www.asc.upenn.edu/sites/default/files/2021-03/Computing%20Krippendorff%27s%20Alpha-Reliability.pdf). University of Pennsylvania. Bibliografia atualizada em 2013.
