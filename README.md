# Materiais suplementares da dissertação MECAI

**Classificação ordinal do grau de exigência da análise de rotinas batch legadas**  
Danielle Silveira · MECAI/ICMC-USP

Este repositório reúne os códigos e os resultados dos experimentos E1 a E4, os registros da revisão da literatura e os materiais da consulta aos especialistas.

Para conferir os números da dissertação, use as tabelas de resultados e os scripts de verificação. Para executar o método sem acesso às bases institucionais, use os exemplos com dados sintéticos. As bases por rotina e os formulários individuais são de acesso restrito.

## Onde encontrar os materiais

| Material | Conteúdo |
|---|---|
| [Resultados dos experimentos](resultados/) | Métricas, matrizes de confusão, análises de sensibilidade e fronteiras de Pareto. O [guia das tabelas](resultados/PROVENIENCIA.md) identifica a origem de cada conjunto de resultados. |
| [Código dos experimentos](codigo/) | O [guia de execução](codigo/EXECUCAO.md) relaciona os notebooks às bases, aos conjuntos de treinamento e aos testes usados em cada experimento. |
| [Demonstração do E1](demonstracao_e1/) | Notebook de classificação ordinal e seleção de atributos, base sintética com 2.500 registros e código que gera essa base. |
| [Revisão da literatura](literatura/) | [Planilha PRISMA do Capítulo 3](literatura/revisao_principal/PRISMA_Revisao_Principal.xlsx) e [busca no IEEE Xplore sobre a participação de profissionais](literatura/consulta_especialistas/Busca_Mainframe_IEEE_Xplore.xlsx). |
| [Consulta aos especialistas](consulta_especialistas/) | [Seleção das rotinas](consulta_especialistas/selecao_amostra/), [concordância e análises de sensibilidade](consulta_especialistas/metricas_concordancia/), [auditoria da consolidação do E2](consulta_especialistas/auditoria_consolidacao/), [distâncias por classe](consulta_especialistas/distancias_por_classe.csv) e [tempos por grau](consulta_especialistas/tempos_por_grau.csv). |

Os arquivos CSV usam codificação UTF-8 e vírgula como separador.

## Como conferir os resultados do E4

Na pasta principal do repositório, execute o comando com Python 3.

```bash
python codigo/conferir_e4.py
```

O script confere cinco configurações do XGBoost nas mesmas 6.000 rotinas do teste reservado do E2. No E4-A, são os conjuntos de oito e quatro atributos. No E4-B, são os de oito, doze e seis. A conferência usa as matrizes de confusão publicadas e dispensa o treinamento dos modelos. O script recalcula o erro absoluto médio (MAE), o kappa ponderado quadrático (QWK), o F1 macro, as distâncias entre classes e a taxa de erro por classe.

## Como executar a demonstração do E1

Em um ambiente com Python 3.13, execute os comandos a partir da pasta principal do repositório.

```bash
cd demonstracao_e1
python -m pip install -r requirements.txt
cd notebooks
python -m jupyterlab mainframe_feature_selection.ipynb
```

Execute as células na ordem em que aparecem. O notebook já inclui um modo rápido e lê a [base sintética](demonstracao_e1/data/synthetic_mainframe_jobs.csv) distribuída com o projeto. As métricas dessa execução descrevem os dados sintéticos. Os [resultados do E1](resultados/e1/) foram obtidos com os dados da instituição.

Para reproduzir a base sintética, execute o comando abaixo na pasta `demonstracao_e1/`. A semente 42 permite gerar os mesmos 2.500 registros.

```bash
python src/generate_synthetic_data.py --rows 2500 --seed 42
```
