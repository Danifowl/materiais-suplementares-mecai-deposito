# Como consultar os experimentos E1 a E4

Os notebooks desta pasta usam bases institucionais de acesso restrito. Para executar o método com dados públicos, siga as [instruções da demonstração do E1](../README.md#como-executar-a-demonstração-do-e1). Para conferir os números publicados, consulte a [origem das tabelas](../resultados/PROVENIENCIA.md).

## Diretórios de trabalho dos notebooks institucionais

Para executar os notebooks com acesso autorizado às bases, use uma pasta de trabalho fora do repositório público. Os caminhos relativos partem do diretório de execução do Jupyter, que pode ser conferido com `Path.cwd()` após importar `Path` de `pathlib`. O nome da pasta principal é livre. A referência a `sortinghat` em alguns notebooks corresponde ao nome usado no ambiente de trabalho original.

Na organização abaixo, as quatro pastas ficam no mesmo nível. Preserve a grafia de `DAdos_E2` em sistemas que distinguem maiúsculas de minúsculas.

| Etapa | Diretório de execução | Entradas e ordem de execução |
|---|---|---|
| E1 | `DadosE1/` | Coloque `dataframe_mascarado.xlsx` neste diretório. Os dois notebooks de auditoria gravam `E1_AUDITORIA_RESULTADOS.zip`. Para preservar os dois resultados, renomeie ou mova o primeiro ZIP antes de executar a segunda auditoria. |
| E2 | `DAdos_E2/` | A preparação lê `dataframe_mascarado.xlsx` e `Relatorio_cross_sigla_mascarado_v2.xlsx` no diretório atual. Execute primeiro a validação da base consolidada. Os notebooks de classificação e seleção usam os arquivos gerados em `E2_validacao/`. |
| E3 | `DadosE3/` | Execute a preparação antes da comparação e da seleção. Ela lê a base e a partição do E2. Para a conferência com a extração original, o notebook procura `Relatorio_cross_sigla_mascarado_v2.xlsx` no diretório atual. A base enriquecida fica em `E3_validacao/`. |
| E4 | `DadosE4/` | Os notebooks leem a extração do E1 em `DadosE1/` e os arquivos preparados no E2 e no E3. O notebook de decisões binárias grava resultados individuais em `E4_resultados_GA/`. |

Antes de iniciar o E4, confira estes arquivos a partir da pasta principal.

- `DadosE1/dataframe_mascarado.xlsx`
- `DAdos_E2/E2_validacao/E2_consolidado_30000.csv`
- `DAdos_E2/E2_validacao/particao_treino_teste.csv`
- `DadosE3/E3_validacao/E3_base_30000_atributos_variaveis.xlsx`

As bases por rotina, as partições com identificadores e as previsões individuais permanecem no ambiente de acesso restrito. Para executar o exemplo público, siga o roteiro da [demonstração com dados sintéticos](../README.md#como-executar-a-demonstração-do-e1).

## Notebooks por experimento

### E1 • Seleção de atributos

O E1 usa a extração de outubro de 2025 e preserva os registros das relações entre jobs e procedimentos.

- [Comparação dos métodos de seleção](e1/Mainframe_modernization_artigo_com_baselines.ipynb)
- [Busca genética e enumeração dos 4.095 subconjuntos](e1/Mainframe_modernization_artigo_com_fronteira_exata_V18.ipynb), com a enumeração na célula 21
- [Sensibilidade dos classificadores](e1/E1_Auditoria_Completa_Executar_Localmente%282%29.ipynb)
- [Convergência e comparação dos seletores](e1/E1_Auditoria_Completa_v1_1_Corrigida%282%29.ipynb)

A auditoria do E1 registrou Python 3.13.9, NumPy 2.3.5, pandas 2.3.3, scikit-learn 1.7.2 e XGBoost 3.1.3.

### E2 • Ampliação para 30 aplicações

A [preparação do E2](e2/E2_Validacao_Final_Base_Consolidada.ipynb) usa as extrações do E1 e do E2. Quando uma rotina aparece em várias linhas do E2, a consolidação mantém a de maior classe. Em caso de empate, prevalece a primeira linha na ordem da extração.

A base consolidada e a divisão entre treino e teste alimentam a [avaliação dos 12 atributos](e2/E2_Classificadores_12_Atributos_E1%282%29.ipynb) e a [avaliação do trio do E1 e da nova seleção genética](e2/E2_GA_Multiobjetivo_Protocolo_E1%282%29.ipynb).

### E3 • Dependências de arquivos

A [preparação e auditoria dos atributos](e3/E3_Preparacao_Auditoria_18_Atributos_Revisado%282%29.ipynb) preserva as rotinas, as classes e a partição do E2. Quatro atributos descrevem as relações de leitura de arquivos. A [comparação dos classificadores](e3/E3_Classificadores_Comparacao_E2_12_vs_E3_16%282%29.ipynb) usa 12 e 16 atributos. A [busca genética](e3/E3_GA_Multiobjetivo_16_Atributos%281%29.ipynb) considera os 16 candidatos.

### E4 • Retirada dos preditores diretos

O E4 preserva as classes originais e retira dos preditores os quatro atributos usados diretamente na rotulagem. A análise usa o E1 integral, o E2 consolidado, a partição do E2 e a base enriquecida do E3.

- [Classificadores dos cenários A e B](e4/E4_A_B_Sem_Atributos_da_Regra_Classificadores%281%29.ipynb)
- [Seleção de atributos em cada cenário](e4/E4_GA%281%29.ipynb)
- [Decisões do XGBoost nos limiares do E4-B](e4/E4_GA_bin.ipynb). As células 10 e 11 permitem examinar os conjuntos de 8, 12 e 6 atributos. O repositório contém as [contagens agregadas](../resultados/e4/limiares_frank_hall_agregados.csv). As decisões individuais são de uso institucional.

## Treinamento e teste

| Experimento | Treinamento | Teste |
|---|---|---|
| E1 | 21.663 registros | 5.395 registros |
| E2 | 24.000 rotinas | 6.000 rotinas |
| E3 | Treino do E2 | Teste do E2 |
| E4-A | 27.058 registros do E1 | 30.000 rotinas do E2 e, para comparação com o E4-B, as 6.000 do teste do E2 |
| E4-B | Treino do E2 | Teste do E2 |

No E1 e no E2, a divisão entre treino e teste agrupou os registros por `JOB_NAME`, com semente 42. A validação cruzada de cada cenário usou três partições do treinamento, também agrupadas por `JOB_NAME`.

Na classificação ordinal de Frank e Hall, quatro classificadores estimam se a classe ultrapassa cada limiar (`Y > 0`, `Y > 1`, `Y > 2` e `Y > 3`). A soma das quatro decisões binárias determina a classe prevista.

O algoritmo genético minimiza o erro absoluto médio da regressão logística ordinal em validação cruzada e o número de atributos. A seleção preserva soluções não dominadas segundo o critério de Pareto. As buscas principais usaram 60 indivíduos, 50 gerações e dez repetições, com sementes de 42 a 51.

## Identificação dos arquivos

O [registro de origem](ORIGENS.csv) informa o tratamento de cada notebook e os códigos SHA-256 do arquivo original e da cópia publicada. Para conferir um arquivo baixado do repositório, compare seu SHA-256 com a coluna `sha256_copia`.
