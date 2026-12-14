# Seleção das rotinas avaliadas pelos especialistas

A consulta reuniu dez rotinas de dez aplicações. Para cada uma das cinco classes do Modelo de Referência, foram escolhidas duas rotinas com características distintas. A classe veio do E2. O agrupamento usou os dados enriquecidos do E3 para identificar perfis diferentes dentro de cada classe.

## Como executar o exemplo

Abra um ambiente virtual com Python 3.12 e execute os comandos nesta pasta.

```bash
python -m pip install -r requirements.txt
python executar.py
python -m unittest -v
```

O programa cria a pasta `saida_demo`. Para repetir a execução sem substituir os arquivos, indique uma pasta nova, por exemplo `python executar.py --saida saida_2`.

O exemplo combina 30 SIGLAs, cinco classes e seis perfis em 900 registros fictícios. O gerador atribui as classes e marca todas as linhas como treino para testar as cotas e a seleção dos pares. A distribuição das rotinas, a divisão entre treino e teste e as avaliações dos profissionais são próprias do estudo original. O exemplo começa com as bases consolidadas.

## Como a amostra foi formada

### 1. Preparação dos atributos

O [código de preparação](preparacao.py) verifica se há uma linha por par `SIGLA` e `JOB_NAME`. O agrupamento exploratório considerou as 30.000 rotinas. A matriz excluiu os identificadores, a classe, a partição experimental e os quatro atributos usados diretamente na rotulagem.

| Atributos | Tratamento |
|---|---|
| `BIBLIOTECA`, `CALENDARIO` | Codificação *one-hot*, com uma categoria para valores ausentes. |
| `EH_PROC`, `LE_ARQ_OUTRA_SIGLA`, `OUTROS_LEEM_ARQ_DELE` | Representação binária (0 ou 1) e preenchimento de eventuais ausências pela moda. |
| `QTD_COND_ENT`, `QTD_COND_SAI`, `QTDA_STEPS`, `MIPS_MENSAL`, `QTD_SIGLAS_LEEM_DELE`, `QTD_JOBS_LEEM_DELE` | Transformação pelo logaritmo natural de 1 + x, preenchimento de eventuais ausências pela mediana e padronização. |

### 2. Comparação dos agrupamentos

O [script de agrupamento](agrupamento.py) utiliza o algoritmo k-means de Lloyd com distância euclidiana. Para cada quantidade de grupos, de dois a oito, o programa ajusta o modelo com as sementes 42, 43 e 44. Cada ajuste usa cinco inicializações e até 200 iterações. A solução escolhida é a de menor inércia, medida pela soma dos quadrados das distâncias aos centroides.

**Como ler a coluna `N_INICIALIZACOES`.** O valor 3 indica quantas sementes o programa testou. Cada uma das três execuções usa `n_init=5`, totalizando 15 inicializações por valor de k. O índice de Rand ajustado (ARI) compara, duas a duas, as três partições resultantes.

A silhueta mede a separação entre os grupos. O cálculo usa uma amostra de até 1.500 rotinas com semente 42. O ARI médio indica a estabilidade dos grupos entre as execuções, descontada a concordância esperada ao acaso.

Na [comparação com os dados da pesquisa](referencia/comparacao_k_c2.csv), a solução com seis grupos apresentou a maior silhueta (0,38994) e ARI médio de 0,99143. A semente 44 produziu a menor inércia para esse número de grupos. O arquivo reúne as sete linhas do cenário C2 da aba original `comparacao_k`. A demonstração mantém seis grupos para reproduzir o procedimento de seleção, mesmo que os dados fictícios favoreçam outro valor de k.

### 3. Escolha dos pares

Depois do agrupamento, o [script de seleção](selecao.py) associa os grupos às classes do E2. O programa ordena as rotinas por SIGLA e nome do job e percorre as cotas registradas em `COTAS_POR_CLASSE`. O sorteio entre candidatas elegíveis usa a semente 20261031 e exclui as SIGLAs já selecionadas. Assim, a pré-seleção reúne cinco candidatas por classe, de 25 SIGLAs distintas.

A pesquisadora escolheu intencionalmente os pares registrados em `PARES_ESCOLHIDOS`. O programa verifica se as duas rotinas de cada classe pertencem ao treino e a grupos distintos. A semente 20261102 define a ordem de apresentação dos dez casos. Essa amostra permite comparar casos contrastantes, sem estimar a concordância no portfólio inteiro.

## Arquivos gerados

- `comparacao_k.csv` e `tamanhos.csv` apresentam as métricas e os tamanhos dos grupos da execução local.
- `classes_grupos.csv` cruza as classes do E2 com os seis grupos.
- `pares.csv` registra os códigos, as classes e os grupos dos casos selecionados. Os códigos podem coincidir com os do estudo porque as cotas, as posições e a ordem são fixas. As rotinas do exemplo são fictícias.

## Uso com bases autorizadas

Em ambiente autorizado, indique os arquivos locais e uma nova pasta de saída fora do repositório.

```bash
python executar.py --e2 base.csv --e3 base.xlsx --saida saida_local
```

O CSV do E2 deve conter `SIGLA`, `JOB_NAME` e `CLASS` (0 a 4). A primeira aba do E3 deve conter essas colunas, os 11 atributos da tabela e `PARTICAO_E2` (treino ou teste). Os pares de chaves devem ser únicos e as classes devem coincidir nas duas bases. Preserve a ordem original das linhas do E3.

Os números dos grupos são identificadores e podem variar conforme a ordem dos dados, as versões dos pacotes e o ambiente de execução. Confira a correspondência com os grupos originais antes de aplicar as cotas. O programa interrompe a seleção quando uma cota ou um par é incompatível com os dados. Para usar grupos já calculados na aba `rotinas_clusters`, consulte `python selecao.py --help`.

## Referências metodológicas

O [arquivo BibTeX](referencias.bib) reúne os trabalhos de Lloyd (1982) sobre o algoritmo, Rousseeuw (1987) sobre a silhueta e Hubert e Arabie (1985) sobre o índice de Rand ajustado.
