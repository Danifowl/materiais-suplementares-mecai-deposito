# Auditoria da consolidação do E2

A seleção intencional de duas rotinas de grupos distintos em cada classe permitiu comparar casos com o mesmo rótulo e características diferentes. As justificativas sobre a AM-10 motivaram uma verificação posterior à consulta. A contagem considera toda a extração do E2 antes da consolidação. A unidade é o par SIGLA e JOB_NAME.

## Como executar

Use Python 3.9 ou posterior na pasta deste arquivo. Não há dependências externas.

```bash
python auditoria.py
python -m unittest -v
```

O exemplo inteiramente fictício contém 10 linhas de seis rotinas, quatro de classe 4, três com cadastro divergente e uma com o padrão investigado. Inclui uma linha repetida e o mesmo nome de job em duas SIGLAs. Os testes verificam também que a execução e o planejamento do job devem aparecer na mesma linha.

## Critérios

A entrada é um CSV UTF-8 separado por vírgulas, com o cabeçalho de sintetico.csv. As duas chaves devem estar preenchidas. Os quatro indicadores usam S ou N. A contagem utiliza registros já integrados. Ela não reconstrói as consultas ao agendador.

- Uma rotina pertence à classe 4 consolidada se alguma linha tem execução observada e ausência de cadastro ou de planejamento. A classe máxima prevalece.
- Há divergência de cadastro se CADASTRO_CTM apresenta S e N para a mesma rotina.
- Um caso similar à AM-10 requer simultaneamente uma linha de job (EH_PROC=N) com execução, cadastro e planejamento e outra de PROC (EH_PROC=S) com execução e sem cadastro. Cada par conta uma vez. Os totais se sobrepõem.

## Resultados e limites

O arquivo resultados_agregados.csv contém somente as contagens da pesquisa. Das 30.000 rotinas, 305 tinham cadastro divergente. Destas, 297 atendiam ao padrão, equivalentes a 0,99% do total e a 2,55% das 11.667 rotinas da classe 4. Não houve reclassificação. O padrão não comprova erro cadastral ou maior dificuldade técnica.

O exemplo sintético permite conferir a lógica. A reprodução dos totais empíricos exige a extração institucional, que não é distribuída. O programa aceita um caminho de CSV como argumento e só exibe totais. Mantenha todos os dados institucionais, inclusive versões mascaradas, fora do repositório e em ambiente autorizado.
