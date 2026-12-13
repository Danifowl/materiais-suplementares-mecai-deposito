import tempfile
import unittest
from metricas import Path, exemplo, analisar, coincidencias, alfa, np, sensibilidade
from verificar import verificar


class Consulta(unittest.TestCase):
    def test_publicacao(self):
        verificar()

    def test_demonstracao(self):
        with tempfile.TemporaryDirectory() as tmp:
            x,y = exemplo()
            analisar(x,y,Path(tmp)/"demo")
            self.assertEqual(len(list((Path(tmp)/"demo").glob("*.csv"))),4)

    def test_acordo(self):
        x = np.array([[0,1,4],[0,1,4]],float)
        self.assertEqual(alfa(coincidencias(x))["alfa"],1)

    def test_sem_par(self):
        x = np.array([[0,1,4],[0,1,np.nan]],float)
        self.assertEqual(alfa(coincidencias(x))["N"],4)

    def test_escala(self):
        x,y = exemplo()
        x[0,0] = 5
        with self.assertRaises(ValueError):
            analisar(x,y,Path("saida_invalida"))

    def test_sensibilidade(self):
        x,y = exemplo()
        x[4,5]=3
        y[5]=3
        with tempfile.TemporaryDirectory() as tmp:
            sensibilidade(x,y,Path(tmp))
            self.assertEqual(x[4,5],3)
