# Materiais suplementares da dissertação MECAI

**Classificação ordinal do grau de exigência da análise de rotinas batch legadas**  
Danielle Silveira · MECAI/ICMC-USP

Este repositório reúne os resultados agregados dos experimentos E1 a E4, os notebooks que sustentam a análise e os registros da revisão da literatura e da busca de apoio à consulta com especialistas. A demonstração do método utiliza uma base sintética de 2.500 registros. As bases institucionais por rotina são de acesso restrito.

## Conteúdo

| Pasta | Arquivos |
|---|---|
| [Resultados](resultados/) | Métricas, matrizes de confusão, análise de sensibilidade e fronteiras de Pareto. O E1 inclui a enumeração dos 4.095 subconjuntos. |
| [Código](codigo/) | Notebooks de preparação e análise de E1 a E4, script de conferência do E4 e [mapa de execução](codigo/EXECUCAO.md). |
| [Literatura](literatura/) | [Planilha PRISMA da revisão principal do Capítulo 3](literatura/revisao_principal/PRISMA_Revisao_Principal.xlsx) e planilha da busca de apoio à consulta com especialistas. |
| [Consulta com especialistas](consulta_especialistas/) | [Agrupamento e seleção das rotinas](consulta_especialistas/selecao_amostra/), [métricas de concordância e análises de sensibilidade](consulta_especialistas/metricas_concordancia/), [auditoria da consolidação dos registros do E2](consulta_especialistas/auditoria_consolidacao/), distâncias por classe de referência e tempos por grau atribuído. |
| [Demonstração do E1](demonstracao_e1/) | Base sintética, gerador e notebook demonstrativo. |

Os CSVs usam codificação UTF-8 e vírgula como separador. A [proveniência dos resultados](resultados/PROVENIENCIA.md) relaciona os arquivos às avaliações descritas na dissertação.

## Conferir os resultados agregados do E4

Execute o comando na raiz do repositório com Python 3.

```bash
python codigo/conferir_e4.py
```

O script recalcula MAE, QWK, F1-macro, distâncias ordinais e taxas de erro por classe a partir das matrizes de confusão.

## Executar a demonstração do E1

Use um ambiente com Python 3.13.

```bash
cd demonstracao_e1
python -m pip install -r requirements.txt
cd notebooks
python -m jupyterlab mainframe_feature_selection.ipynb
```

Execute todas as células em ordem. O notebook usa o CSV incluído e gera métricas para a demonstração. Para regenerar a mesma base, execute `python src/generate_synthetic_data.py --rows 2500 --seed 42` na pasta `demonstracao_e1/`.
