"""Conta rotinas, sem exportar chaves ou registros individuais. Python 3.9+."""
import argparse
import csv
from collections import defaultdict
from pathlib import Path

CHAVE = ('SIGLA', 'JOB_NAME')
SINAIS = ('EH_PROC', 'EXECUTOU_SMF', 'CADASTRO_CTM', 'PLANEJADA')


def contar(linhas):
    grupos = defaultdict(set)
    n = 0
    for n, linha in enumerate(linhas, 1):
        chave = tuple((linha.get(c) or '').strip() for c in CHAVE)
        valores = tuple((linha.get(c) or '').strip().upper() for c in SINAIS)
        if not all(chave) or any(v not in ('S', 'N') for v in valores):
            raise ValueError(f'Registro {n} com chave ausente ou sinal inválido')
        proc, execucao, cadastro, plano = (v == 'S' for v in valores)
        flags = grupos[chave]
        flags.add('com' if cadastro else 'sem')
        if execucao and (not cadastro or not plano):
            flags.add('classe4')  # a classe máxima prevalece na consolidação
        if not proc and execucao and cadastro and plano:
            flags.add('job')
        if proc and execucao and not cadastro:
            flags.add('proc')
    if not n:
        raise ValueError('Entrada sem registros')
    return {
        'registros': n,
        'rotinas': len(grupos),
        'classe_4': sum('classe4' in f for f in grupos.values()),
        'cadastro_divergente': sum({'com', 'sem'} <= f for f in grupos.values()),
        'similares': sum({'job', 'proc'} <= f for f in grupos.values()),
    }


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('csv', type=Path, nargs='?', default=Path(__file__).with_name('sintetico.csv'))
    with p.parse_args().csv.open(encoding='utf-8-sig', newline='') as arquivo:
        for indicador, total in contar(csv.DictReader(arquivo)).items():
            print(indicador, total)
