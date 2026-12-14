# Por que a AM-10 motivou uma auditoria do E2?

Os profissionais que avaliaram a AM-10 mencionaram rotinas predecessoras e sucessoras. O registro usado na classificação, porém, indicava ausência de cadastro no Control-M. Ao conferir a extração original, encontramos cadastro e planejamento pelo nome do job. A busca pelo nome da PROC não encontrou correspondência. Como o E2 manteve o registro com a maior classe, prevaleceu a classe 4.

A auditoria examinou os 38.573 registros do E2 antes da consolidação para identificar outras rotinas com essa combinação. O [script](auditoria.py) lê os dados já integrados. A consulta ao Control-M ocorreu na etapa anterior de preparação dos dados.

## Como conferir a contagem

Na pasta deste arquivo, use Python 3.9 ou posterior. O script utiliza apenas a biblioteca padrão.

```bash
python auditoria.py
python -m unittest -v
```

O [exemplo sintético](sintetico.csv) tem dez linhas e seis rotinas. Quatro pertencem à classe 4, três apresentam divergência de cadastro e uma atende aos critérios da AM-10. A linha repetida e o mesmo nome de job em duas SIGLAs permitem conferir como o programa identifica cada rotina.

## Critérios e resultados da pesquisa

Cada par `SIGLA` e `JOB_NAME` conta uma vez em cada grupo. Os grupos se sobrepõem.

| Grupo | Critério | Rotinas |
|---|---|---:|
| Total do E2 | Pares distintos na extração original | 30.000 |
| Classe 4 | Pelo menos uma linha com execução observada e sem cadastro ou sem planejamento | 11.667 |
| Cadastro divergente | A mesma rotina tem linhas com `CADASTRO_CTM` igual a S e outras com N | 305 |
| Casos semelhantes à AM-10 | A mesma rotina atende às duas condições abaixo | 297 |

1. Uma linha do job (`EH_PROC=N`) registra simultaneamente execução, cadastro e planejamento.
2. Uma linha da PROC (`EH_PROC=S`) registra execução sem correspondência no Control-M.

Os [297 casos](resultados_agregados.csv) representam 0,99% das rotinas do E2 e 2,55% das rotinas da classe 4. A contagem dimensiona o conjunto que merece conferência. Por si só, essa combinação não comprova erro cadastral nem maior dificuldade de análise. As classes dos experimentos foram mantidas.

## Uso com dados institucionais

Para reproduzir as contagens da pesquisa, é necessário acesso autorizado à extração original. O programa aceita como argumento o caminho de um CSV em UTF-8, separado por vírgulas, com o mesmo cabeçalho do exemplo. As duas chaves devem estar preenchidas e os quatro indicadores devem conter S ou N. O programa exibe somente totais. Mantenha os dados institucionais, inclusive os mascarados, fora do repositório.
