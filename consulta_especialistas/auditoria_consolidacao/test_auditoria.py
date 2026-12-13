import csv
import unittest
from pathlib import Path
from auditoria import contar


class Teste(unittest.TestCase):
    def setUp(self):
        with Path(__file__).with_name('sintetico.csv').open(encoding='utf-8') as f:
            self.linhas = list(csv.DictReader(f))

    def test_totais(self):
        self.assertEqual(contar(self.linhas), dict(registros=10, rotinas=6,
                         classe_4=4, cadastro_divergente=3, similares=1))

    def test_sem_dupla_contagem(self):
        self.assertEqual(contar(self.linhas[:3])['similares'], 1)
        self.assertEqual(contar(reversed(self.linhas)), contar(self.linhas))

    def test_sinais_na_mesma_linha(self):
        for caso in (self.linhas[3:5], self.linhas[5:7]):
            self.assertEqual(contar(caso)['similares'], 0)

    def test_siglas_distintas(self):
        self.assertEqual(contar(self.linhas[7:9])['cadastro_divergente'], 0)

    def test_ausencia_nao_e_negativa(self):
        for campo in ('EH_PROC','CADASTRO_CTM','SIGLA'):
            with self.assertRaises(ValueError):
                contar([{**self.linhas[0], campo:''}])
