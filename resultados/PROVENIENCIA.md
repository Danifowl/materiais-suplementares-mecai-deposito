# Origem dos resultados da dissertação

Os links desta página levam aos arquivos publicados. Os nomes das planilhas e dos pacotes de trabalho identificam a origem das tabelas. Para conferir os resultados agregados, basta consultar os CSVs correspondentes.

## E1 • Seleção de atributos e comparação dos métodos

Os [resultados do E1](e1/) vêm do [notebook V18](../codigo/e1/Mainframe_modernization_artigo_com_fronteira_exata_V18.ipynb), da [comparação entre métodos de seleção](../codigo/e1/Mainframe_modernization_artigo_com_baselines.ipynb) e das auditorias complementares.

| O que conferir | Arquivos e origem |
|---|---|
| Menor número de atributos com erro zero | A célula 21 do V18 gerou a [enumeração dos 4.095 subconjuntos](e1/resultados_exatos_e1_4095.csv). Cada linha identifica os atributos incluídos, sua quantidade, a máscara binária e o MAE em validação cruzada. Os mínimos reproduzem os três pontos da [fronteira exata](e1/fronteira_pareto_exata.csv). |
| Desempenho no teste | A [comparação dos modelos](e1/comparacao_modelos_finais.csv) corresponde à célula 29 do V18. O XGBoost recebeu pesos balanceados por observação em cada limiar. A avaliação usou 5.395 registros. |
| Matrizes de confusão | O [CSV](e1/matrizes_regressao_logistica_v18.csv) transcreve as quatro matrizes da [figura](e1/matrizes_regressao_logistica_v18.png) gerada na célula 31 do V18 e na célula 29 do notebook de comparação. Os totais por classe conferem com [metricas_por_classe.csv](e1/metricas_por_classe.csv). |
| Sensibilidade e convergência | A [sensibilidade dos classificadores](e1/sensibilidade_classificadores.csv) foi extraída de `E1_AUDITORIA_RESULTADOS(2).zip`. A [convergência por partição](e1/convergencia_folds.csv) e a [auditoria dos seletores](e1/auditoria_baselines.csv) vieram da cópia identificada como ZIP (4). A [sensibilidade do algoritmo genético](e1/sensibilidade_ga.csv) reúne seis execuções exportadas separadamente. |

## E2 e E3 • Comparação na mesma amostra

| Arquivos | Origem e finalidade |
|---|---|
| [E2](e2/), arquivos `completo_*.csv` | O notebook de classificação do E2 gerou as métricas, a validação cruzada e as matrizes com os 12 atributos. |
| [E2](e2/), arquivos `ga_*.csv` | Abas de `E2_Resultados_GA_Excel_UTF8.xlsx`. A [comparação dos modelos](e2/ga_comparacao_modelos.csv) permite conferir o trio do E1 e o subconjunto selecionado no E2. |
| [E3](e3/), arquivos `comparacao_*.csv` | Abas de `E3_comparacao_classificadores_12_vs_16.xlsx`. A [comparação de 12 e 16 atributos](e3/comparacao_modelos.csv) usa as mesmas rotinas de teste. |
| [E3](e3/), arquivos `ga_*.csv` | Abas de `E3_resultados_GA.xlsx` com a fronteira, os subconjuntos e o desempenho no teste. |

As séries de MAE por geração do E2 e do E3 coincidem nas 500 linhas do [arquivo de convergência](ga_convergencia_e2_e3.csv).

## E4 • Classificação sem os quatro preditores diretos

Na [pasta do E4](e4/), os arquivos `classificadores_*.csv` vieram de `E4_A_B_Classificadores_Resultados.xlsx`. Eles reúnem os resultados dos conjuntos completos, as análises de sensibilidade e as matrizes de confusão. Os arquivos `ga_*.csv` vieram de `E4_GA_Resultados.xlsx` e registram as fronteiras dos cenários A e B e o desempenho dos subconjuntos selecionados.

O [script de conferência](../codigo/conferir_e4.py) recalcula as métricas a partir das matrizes. As [decisões por limiar](e4/limiares_frank_hall_agregados.csv) foram agregadas a partir da aba `Sheet1` de `E4_B_XGBoost_decisoes_binarias.xlsx`, gerada pela célula 10 do [notebook de limiares](../codigo/e4/E4_GA_bin.ipynb). As contagens foram conferidas nas duas versões da planilha. Uma divergência em um limiar e um erro na classe final são contagens distintas.

## Consulta aos especialistas • Apêndice C

| Etapa | Onde conferir |
|---|---|
| Seleção das rotinas | A [comparação dos agrupamentos](../consulta_especialistas/selecao_amostra/referencia/comparacao_k_c2.csv) usa os atributos do E3. O [exemplo de seleção](../consulta_especialistas/selecao_amostra/) usa dados fictícios. |
| Graus e tempos | As [distâncias por classe](../consulta_especialistas/distancias_por_classe.csv) e os [tempos por grau](../consulta_especialistas/tempos_por_grau.csv) foram transcritos das tabelas do Capítulo 5 identificadas por `tab:consulta-distancias` e `tab:consulta-tempos-grau` na versão 14 do projeto LaTeX. |
| Concordância | As [contagens e matrizes de coincidências](../consulta_especialistas/metricas_concordancia/resultados/) permitem recalcular os indicadores e conferir a análise de sensibilidade da AM-06. |
| Consolidação do E2 | Os [totais da auditoria](../consulta_especialistas/auditoria_consolidacao/resultados_agregados.csv) vêm dos registros anteriores à consolidação. O [exemplo da AM-10](../consulta_especialistas/auditoria_consolidacao/) mostra como a contagem funciona. |
