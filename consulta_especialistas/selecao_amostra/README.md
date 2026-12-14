# Seleção de rotinas para a consulta exploratória

O Modelo de Referência atribuiu as classes às rotinas do E2. Para apresentar dois casos de perfis distintos dentro de cada classe, a pesquisa combinou essas classes com os grupos obtidos a partir da representação enriquecida do E3. Os grupos não têm ordem de exigência.

## Demonstração local

Em um ambiente virtual com Python 3.12, abra esta pasta e execute os comandos abaixo. As versões fixadas são as testadas nesta adaptação pública.

```bash
python -m pip install -r requirements.txt
python executar.py
python -m unittest -v
```

A execução gera uma pasta nova chamada `saida_demo`. Para repetir, use por exemplo `python executar.py --saida saida_2`. Uma pasta existente é preservada.

O gerador didático cria 900 linhas fictícias, combinando 30 SIGLAs, cinco classes e seis perfis. Todas as linhas são marcadas como treino para exercitar as cotas e os pares registrados. As classes são fornecidas pelo gerador. Ele não simula a distribuição institucional, a rotulagem, a divisão treino/teste ou as respostas dos profissionais. A coleta em sistemas corporativos fica fora do código público. O procedimento começa com as bases consolidadas.

## Como a amostra foi formada

1. **Preparação**. O módulo `preparacao.py` verifica a unidade SIGLA–JOB_NAME. Usa BIBLIOTECA e CALENDARIO com categoria explícita para ausências e one-hot. EH_PROC, LE_ARQ_OUTRA_SIGLA e OUTROS_LEEM_ARQ_DELE usam 0/1 e imputação pela moda. QTD_COND_ENT, QTD_COND_SAI, QTDA_STEPS, MIPS_MENSAL, QTD_SIGLAS_LEEM_DELE e QTD_JOBS_LEEM_DELE passam por log1p, imputação pela mediana e padronização. Identificadores, CLASS, PARTICAO_E2 e os quatro atributos diretos da regra ficam fora da matriz. A preparação usa o conjunto completo para esta análise exploratória.
2. **Agrupamento**. O módulo `agrupamento.py` executa K-Means de Lloyd com distância euclidiana, de 2 a 8 grupos, sementes 42, 43 e 44, cinco inicializações por semente e limite de 200 iterações. Para cada k, conserva a solução de menor soma de distâncias quadráticas aos centroides. A silhueta compara a proximidade dentro do grupo com a proximidade ao grupo vizinho em uma amostra de até 1.500 linhas, semente 42. O ARI médio compara os três pares de partições obtidos com sementes diferentes, ajustando a concordância pelo acaso. Mede estabilidade das inicializações na mesma base.
3. **Referência histórica**. O arquivo `referencia/comparacao_k_c2.csv` contém somente as sete linhas agregadas do cenário C2 da aba comparacao_k da execução original. Nas 30.000 rotinas, k = 6 apresentou a maior silhueta (0,38994), ARI médio de 0,99143 e semente 44 na solução de menor inércia. O protocolo da consulta registra o uso de seis grupos. Não se pressupõe uma regra prévia automática de maximização da silhueta. O código mantém k = 6 para reproduzir esse procedimento, mesmo quando outro k tem maior silhueta no exemplo.

   No CSV histórico e na saída local, a coluna `N_INICIALIZACOES` registra a quantidade de sementes externas (3). Para cada valor de k, o código ajusta o KMeans com três sementes (42, 43 e 44) e cinco inicializações internas por ajuste (`n_init=5`). São 15 inicializações internas no total por k. O ARI compara as três partições resultantes, uma por semente.

4. **Pré-seleção**. Após o ajuste, as classes do E2 são associadas aos grupos por chave. Em ordem de SIGLA e JOB_NAME, o módulo `selecao.py` percorre as cotas de COTAS_POR_CLASSE na ordem registrada e sorteia entre candidatas elegíveis com random.Random(20261031), excluindo SIGLAs já usadas. São cinco candidatas por classe, em 25 SIGLAs. Os códigos E2 são atribuídos na ordem da seleção.
5. **Escolha intencional**. PARES_ESCOLHIDOS registra as posições previamente escolhidas pela pesquisadora. O programa verifica treino e grupos distintos em cada par, depois embaralha os dez códigos com a semente 20261102. O resultado reconstitui a decisão documentada. A seleção não estima concordância no portfólio.

## Saídas e limites

- `comparacao_k.csv` e `tamanhos.csv` registram métricas e tamanhos da execução local.
- `classes_grupos.csv` cruza as classes com a solução de seis grupos após o ajuste.
- `pares.csv` contém códigos de posição, classes e grupos. A coincidência dos códigos com a pesquisa decorre das cotas, dos pares e da ordem fixados. Não identifica as mesmas rotinas.

Para outra base local autorizada, execute `python executar.py --e2 base.csv --e3 base.xlsx --saida saida_local` em ambiente apropriado. O CSV do E2 deve conter SIGLA, JOB_NAME e CLASS (0 a 4). A primeira aba do E3 deve ter essas colunas, os 11 atributos e PARTICAO_E2 (treino ou teste). As chaves devem ser únicas e as classes coincidentes. Preserve a ordem original das linhas do E3. Se os grupos originais já estiverem disponíveis, `python selecao.py --help` descreve a execução a partir da aba rotinas_clusters.

Os números dos grupos são arbitrários e podem mudar com a base, a ordem, as versões e o ambiente de cálculo. A reprodução exata exige conferir os rótulos originais antes de reaplicar as cotas. O script interrompe a seleção se uma cota for inviável ou um par não satisfizer os critérios. Não procure outra semente para forçar o resultado. Mantenha dados e saídas institucionais em ambiente autorizado e fora do repositório.

As referências metodológicas de Lloyd, Rousseeuw e Hubert e Arabie constam em `referencias.bib`.
