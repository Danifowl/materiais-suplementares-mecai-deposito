# Notebooks dos experimentos

A execução dos notebooks de E1 a E4 requer as bases institucionais autorizadas. A demonstração sintética do E1 tem instruções no [README](../README.md). [ORIGENS.csv](ORIGENS.csv) registra os hashes e os ajustes de cada cópia.

| Etapa | Notebooks | Entradas |
|---|---|---|
| E1 — Classificação, seleção, fronteira exata e sensibilidade | `Mainframe_modernization_artigo_com_baselines.ipynb`, `Mainframe_modernization_artigo_com_fronteira_exata_V18.ipynb` e os dois notebooks de auditoria em `e1/`. | Base E1. |
| E2 — Consolidação e avaliação com 12 atributos | `E2_Validacao_Final_Base_Consolidada.ipynb`, `E2_Classificadores_12_Atributos_E1(2).ipynb` e `E2_GA_Multiobjetivo_Protocolo_E1(2).ipynb`. | Extratos E1 e E2 para preparação. Base consolidada e partição E2 para modelagem. |
| E3 — Enriquecimento e comparação de 12 e 16 atributos | `E3_Preparacao_Auditoria_18_Atributos_Revisado(2).ipynb`, `E3_Classificadores_Comparacao_E2_12_vs_E3_16(2).ipynb` e `E3_GA_Multiobjetivo_16_Atributos(1).ipynb`. | Base e partição do E2, com atributos de relações e consumo de arquivos. |
| E4 — Avaliação após a retirada dos quatro atributos diretamente usados na rotulagem | `E4_A_B_Sem_Atributos_da_Regra_Classificadores(1).ipynb`, `E4_GA(1).ipynb` e `E4_GA_bin.ipynb`. | E1 integral, E2 consolidado, partição E2 e base E3 com 16 atributos. |

No V18, a célula 21 avalia os 4.095 subconjuntos do E1. Em `E4_GA_bin.ipynb`, as células 10 e 11 registram as decisões nos limiares ordinais para 8, 12 e 6 atributos. A exportação individual dessas decisões é de uso institucional.

A auditoria do E1 registra Python 3.13.9, NumPy 2.3.5, pandas 2.3.3, scikit-learn 1.7.2 e XGBoost 3.1.3.
