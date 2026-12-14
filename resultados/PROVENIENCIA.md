# Proveniência das tabelas

| Caminho | Origem | Remissão |
|---|---|---|
| `e1/` | CSVs originais do V18 e do notebook de baselines. `sensibilidade_classificadores.csv` vem de `E1_AUDITORIA_RESULTADOS(2).zip`; `convergencia_folds.csv` e `auditoria_baselines.csv` vêm do ZIP (4). `sensibilidade_ga.csv` é a exportação autônoma de seis execuções. | Fronteira exata, sensibilidade e seleção inicial do E1. |
| `e1/resultados_exatos_e1_4095.csv` | Exportação de `resultados_exatos` da célula 21 do V18, fornecida pela autora. Cada linha contém a máscara, os atributos, a cardinalidade e o MAE-CV. A conferência verificou as 4.095 máscaras não vazias de 12 atributos e recuperou os três pontos e as soluções da fronteira arquivada. | Enumeração exata do E1 no Capítulo 5. |
| `e1/matrizes_regressao_logistica_v18.*` | Figura preservada na célula 31 do V18 e na célula 29 do notebook de baselines. O CSV transcreve as quatro matrizes da figura, com suportes conferidos em `metricas_por_classe.csv`. | Teste reservado E1, 5.395 registros por configuração. |
| `e2/ga_*.csv` | Abas correspondentes de `E2_Resultados_GA_Excel_UTF8.xlsx`. | Trio do E1, fronteira, seleção e avaliação do E2. |
| `e2/completo_*.csv` | CSVs de métricas, validação cruzada, classes e matrizes de `E2_Classificadores_12_Atributos_E1`. | Comparação com o conjunto de 12 candidatos. |
| `e3/comparacao_*.csv` | Abas de `E3_comparacao_classificadores_12_vs_16.xlsx`. | Comparação E2 (12) × E3 (16). |
| `e3/ga_*.csv` | Abas de `E3_resultados_GA.xlsx`. | Fronteira, avaliação da busca e desempenho E3. |
| `ga_convergencia_e2_e3.csv` | Série de MAE por geração exportada dos dois experimentos. Os valores de E2 e E3 coincidem nas 500 linhas. | Convergência do GA em E2 e E3. |
| `e4/classificadores_*.csv` | Abas de `E4_A_B_Classificadores_Resultados.xlsx`. | Classificadores completos, sensibilidades e matrizes. |
| `e4/ga_*.csv` | Abas de `E4_GA_Resultados.xlsx`. | Fronteiras A/B, desempenho dos subconjuntos e erros. |
| `e4/limiares_frank_hall_agregados.csv` | Agregação de `Sheet1` de `E4_B_XGBoost_decisoes_binarias.xlsx`, exportada pela célula 10 de `E4_GA_bin.ipynb`. Contagens conferidas nas duas versões da planilha. | Discussão de E4-B, Capítulos 5 e 6. |
| `../consulta_especialistas/distancias_por_classe.csv` e `tempos_por_grau.csv` | Tabelas `tab:consulta-distancias` e `tab:consulta-tempos-grau` do Capítulo 5, ZIP (14). | Contagens por classe e tempos por grau. |
| [Seleção da amostra](../consulta_especialistas/selecao_amostra/) | A tabela histórica de comparação de k usa a representação enriquecida do E3. A demonstração utiliza dados fictícios. | Capítulo 4 e Apêndice C.2. |
| [Concordância](../consulta_especialistas/metricas_concordancia/) | Contagens e matrizes de coincidências agregadas das avaliações disponíveis. O verificador recalcula os indicadores e a sensibilidade. | Capítulo 5 e Apêndice C.2. |
| [Auditoria da consolidação](../consulta_especialistas/auditoria_consolidacao/) | Totais dos registros originais do E2. O exemplo sintético verifica a lógica da contagem. | Capítulo 6 e Apêndice C.3. |
| `e1/comparacao_modelos_finais.csv` | Avaliação final registrada na célula 29 do [notebook V18](../codigo/e1/Mainframe_modernization_artigo_com_fronteira_exata_V18.ipynb). Antes do ajuste do XGBoost, foram calculados pesos balanceados por observação para cada limiar ordinal. | Teste reservado do E1, com 5.395 registros. |
