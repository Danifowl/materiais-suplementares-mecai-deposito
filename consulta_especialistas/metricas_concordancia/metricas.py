"""Métricas descritivas da consulta. Matrizes de entrada: avaliadores x rotinas."""
import argparse
import csv
from pathlib import Path
import numpy as np
import krippendorff

BASE = Path(__file__).resolve().parent
GRAUS = np.arange(5)
PERFIS = {"PCP":[0,1], "COBOL":[2,3], "JCL_agendamento":[4]}


def gravar(pasta, nome, linhas):
    with (pasta / nome).open("x", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(linhas[0]),lineterminator="\n")
        writer.writeheader()
        writer.writerows(linhas)


def resumo(recorte, valores):
    v = valores[np.isfinite(valores)]
    if not len(v):
        raise ValueError("Recorte sem avaliações")
    n = np.bincount(np.abs(v).astype(int), minlength=5)
    return dict(recorte=recorte, N=len(v), abaixo=int(sum(v<0)), igual=int(n[0]),
                acima=int(sum(v>0)), **{f"n{i}":int(f) for i,f in enumerate(n)},
                exata_pct=100*n[0]/len(v), ate_1_pct=100*n[:2].sum()/len(v),
                ge_2_pct=100*n[2:].sum()/len(v), distancia_media=float(n@GRAUS/len(v)))


def coincidencias(x):
    o = np.zeros((5,5))
    for coluna in x.T:
        v = coluna[np.isfinite(coluna)].astype(int)
        if len(v)>=2:
            f = np.bincount(v,minlength=5)
            o += (np.outer(f,f)-np.diag(f))/(len(v)-1)
    return o


def alfa(o):
    marg = o.sum(axis=0)
    n = marg.sum()
    if n<2 or np.count_nonzero(marg)<2:
        raise ValueError("Sem pares ou variação para estimar alfa")
    mid = np.cumsum(marg)-marg/2
    delta = (mid[:,None]-mid[None,:])**2
    e = (np.outer(marg,marg)-np.diag(marg))/(n-1)
    do, de = (np.sum(m*delta)/n for m in (o,e))
    return dict(N=int(round(n)),Do=do,De=de,alfa=1-do/de)


def analisar(x,y,pasta):
    x,y = np.asarray(x,float),np.asarray(y,float)
    if (x.shape!=(5,10) or y.shape!=(10,) or not np.isin(y,GRAUS).all()
            or not np.isin(x[~np.isnan(x)],GRAUS).all()):
        raise ValueError("Esperam-se 5 avaliadores, 10 rotinas e graus 0 a 4 ou NaN")
    pasta.mkdir(parents=True,exist_ok=False)
    d = x-y
    ref = [resumo("geral",d)]
    ref.extend(resumo(f"classe_{k}",d[:,y==k]) for k in GRAUS)
    ref.extend(resumo(nome,d[idx]) for nome,idx in PERFIS.items())
    gravar(pasta,"referencia.csv",ref)
    comum = np.isfinite(x).all(axis=0)
    coef,pares,matrizes = [],[],[]
    for corte,mask in [("disponiveis",np.ones(len(y),bool)),("comuns",comum)]:
        for nome,idx in {"geral":list(range(5)),**PERFIS}.items():
            if len(idx)<2:
                continue
            z = x[idx][:,mask]
            z = z[:,np.isfinite(z).sum(axis=0)>=2]
            o = coincidencias(z)
            linha = dict(recorte=nome,base=corte,rotinas=z.shape[1],**alfa(o))
            controle = krippendorff.alpha(reliability_data=z,value_domain=GRAUS,
                                         level_of_measurement="ordinal")
            np.testing.assert_allclose(linha["alfa"],controle,rtol=0,atol=1e-12)
            coef.append(linha)
            for i,vetor in enumerate(o):
                matrizes.append(dict(recorte=nome,base=corte,grau=i,
                                     **{f"g{j}":v for j,v in enumerate(vetor)}))
            if len(idx)==2:
                p = resumo(nome,z[0]-z[1])
                pares.append(dict(base=corte,**{k:v for k,v in p.items()
                                                 if k not in ("abaixo","igual","acima")}))
    gravar(pasta,"alfa.csv",coef)
    gravar(pasta,"pares.csv",pares)
    gravar(pasta,"coincidencias.csv",matrizes)


def exemplo():
    rng = np.random.default_rng(20261213)
    y = np.repeat(GRAUS,2)
    x = rng.integers(0,5,(5,10)).astype(float)
    x[2:4,-1] = np.nan
    return x,y


if __name__=="__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--saida",type=Path,default=Path("saida_demo"))
    p.add_argument("--entrada",type=Path,help="CSV local consolidado. Ver README.")
    args=p.parse_args()
    if args.entrada:
        m=np.loadtxt(args.entrada,delimiter=",",skiprows=1)
        x,y=m[:,1:].T,m[:,0]
    else:
        x,y=exemplo()
    analisar(x,y,args.saida)
    print("Resultados em",args.saida)


def sensibilidade(x,y,pasta):
    """Aplicar somente à matriz consolidada na ordem dos casos do estudo."""
    if x.shape!=(5,10) or x[4,5]!=3 or y[5]!=3:
        raise ValueError("Verifique ordem e registro da AM-06.")
    linhas = []
    for nome,valor in [("principal",3),("exclusao",np.nan),("hipotese_4",4)]:
        z = x.astype(float).copy()
        z[4,5] = valor
        linhas.append(resumo(nome,z-y))
    gravar(pasta,"sensibilidade.csv",linhas)
