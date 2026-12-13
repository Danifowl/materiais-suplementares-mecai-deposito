"""Recalcula os indicadores publicados a partir de contagens e coincidências."""
import csv
from metricas import BASE, alfa, GRAUS, np


def ler(nome):
    with (BASE/"resultados"/nome).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def verificar():
    for arquivo in ["referencia.csv","pares.csv","sensibilidade.csv"]:
        for r in ler(arquivo):
            n = np.array([int(r[f"n{i}"]) for i in GRAUS])
            N = n.sum()
            esperado = [N,100*n[0]/N,100*(n[0]+n[1])/N,100*n[2:].sum()/N,n@GRAUS/N]
            campos = ["N","exata_pct","ate_1_pct","ge_2_pct","distancia_media"]
            np.testing.assert_allclose(esperado,[float(r[c]) for c in campos],atol=1e-10)
            if "igual" in r:
                np.testing.assert_equal([int(r["igual"]),int(r["abaixo"])+int(r["acima"])],[n[0],N-n[0]])
    dados = ler("referencia.csv")
    for grupo in [dados[1:6],dados[6:]]:
        for k in ["N","abaixo","igual","acima","n0","n1","n2","n3","n4"]:
            np.testing.assert_equal(sum(int(r[k]) for r in grupo),int(dados[0][k]))
    for r in ler("alfa.csv"):
        rec = [f for f in ler("coincidencias.csv") if
               (r["recorte"],r["base"])==(f["recorte"],f["base"])]
        np.testing.assert_equal([int(f["grau"]) for f in rec],list(range(5)))
        o = np.array([[float(f[f"g{i}"]) for i in GRAUS] for f in rec])
        np.testing.assert_allclose(o,o.T)
        a = alfa(o)
        for chave in a:
            np.testing.assert_allclose(a[chave],float(r[chave]),atol=1e-12,rtol=0)
        print(r["recorte"],r["base"],round(a["alfa"],6))
    original = BASE.parent/"distancias_por_classe.csv"
    if original.exists():
        with original.open(encoding="utf-8-sig") as f:
            for r in csv.DictReader(f):
                k = r["classe_referencia"]
                linha = dados[0 if k=="Total" else 1+int(k)]
                np.testing.assert_equal([int(r[c]) for c in ["graus_validos","abaixo","igual","acima","distancia_ge_2"]],
                    [int(linha[c]) for c in ["N","abaixo","igual","acima"]]+[sum(int(linha[f"n{i}"]) for i in (2,3,4))])
        print("Conferido com distancias_por_classe.csv")
    print("Indicadores conferidos.")


if __name__=="__main__":
    verificar()
