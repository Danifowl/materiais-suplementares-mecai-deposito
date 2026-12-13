import unittest
import tempfile
from pathlib import Path
import pandas as pd
from executar import exemplo, executar
from preparacao import preparar
from selecao import COLUNA_GRUPO, selecionar_amostra

class TestConsulta(unittest.TestCase):
    def test_fluxo(self):
        with tempfile.TemporaryDirectory() as t:
            destino = Path(t)/"demo"
            executar(*exemplo(),destino)
            pares = pd.read_csv(destino/"pares.csv")
            self.assertEqual(len(pares),10)
            self.assertEqual(pares.groupby("CLASS")[COLUNA_GRUPO].nunique().tolist(),[2]*5)
            self.assertFalse({"SIGLA","JOB_NAME"}.intersection(pares.columns))
            pares["PARTICAO_E2"]="teste"
            with self.assertRaises(ValueError):
                selecionar_amostra(pares)

    def test_independencia_do_ajuste(self):
        _, base = exemplo()
        z = preparar(base)
        base["CLASS"] = 4
        base["PLANEJADA"] = 1
        self.assertTrue((preparar(base)==z).all())

    def test_chave(self):
        _, base = exemplo()
        with self.assertRaises(ValueError):
            preparar(pd.concat([base,base]))

    def test_referencia(self):
        m = pd.read_csv(Path(__file__).parent/"referencia/comparacao_k_c2.csv")
        self.assertEqual(list(m.K),list(range(2,9)))
        linha=m.loc[m.SILHUETA_AMOSTRA.idxmax()]
        self.assertEqual((linha.K,linha.SEMENTE_SOLUCAO),(6,44))
        self.assertAlmostEqual(linha.ESTABILIDADE_ARI_MEDIA,0.9914295735)
