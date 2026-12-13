"""Executa a demonstração ou processa duas entradas locais já consolidadas."""
import argparse
from pathlib import Path
import pandas as pd
from agrupamento import agrupar
from preparacao import preparar, CONTAGENS
from selecao import (CHAVE, COLUNA_GRUPO, pre_selecionar_candidatas,
                     selecionar_amostra)


def exemplo():
    # Desenho didático completo para que todos os estratos sejam viáveis.
    linhas = []
    for i in range(30):
        for classe in range(5):
            for perfil in range(6):
                row = dict(SIGLA=f"S{i:02}", JOB_NAME=f"J{classe}{perfil}",
                           CLASS=classe, PARTICAO_E2="treino",
                           BIBLIOTECA=f"B{perfil%2}", CALENDARIO=f"C{perfil}",
                           EH_PROC=perfil%2, LE_ARQ_OUTRA_SIGLA=int(perfil>1),
                           OUTROS_LEEM_ARQ_DELE=int(perfil>2))
                for j, nome in enumerate(CONTAGENS):
                    row[nome] = (perfil+1)**2*(j+1) + i%3
                linhas.append(row)
    e3 = pd.DataFrame(linhas)
    return e3[CHAVE+["CLASS"]].copy(), e3


def executar(e2, e3, pasta):
    for base in (e2,e3):
        if not base["CLASS"].isin(range(5)).all():
            raise ValueError("Classe ausente ou fora de 0 a 4.")
    if not e3.PARTICAO_E2.isin(["treino","teste"]).all():
        raise ValueError("Partição deve ser treino ou teste.")
    z = preparar(e3)
    perfis = e3[CHAVE+["CLASS","PARTICAO_E2"]].copy()
    metricas, tamanhos, perfis[COLUNA_GRUPO] = agrupar(z)
    dados = e2[CHAVE+["CLASS"]].merge(perfis, on=CHAVE+["CLASS"],validate="one_to_one")
    if len(dados)!=len(e2) or len(dados)!=len(e3):
        raise ValueError("Divergência de chaves ou classes entre E2 e E3.")
    pasta.mkdir(parents=True,exist_ok=False)
    metricas.to_csv(pasta/"comparacao_k.csv",index=False)
    tamanhos.to_csv(pasta/"tamanhos.csv",index=False)
    pd.crosstab(dados.CLASS,dados[COLUNA_GRUPO]).to_csv(pasta/"classes_grupos.csv")
    pre = pre_selecionar_candidatas(dados.sort_values(CHAVE))
    amostra = selecionar_amostra(pre)
    if len(pre)!=25 or pre.SIGLA.nunique()!=25 or len(amostra)!=10 or amostra.SIGLA.nunique()!=10:
        raise ValueError("Amostra inconsistente.")
    amostra[["CODIGO_AMOSTRA","CODIGO_E2","CLASS",COLUNA_GRUPO]].to_csv(
        pasta/"pares.csv",index=False)
    print("25 candidatas de 25 SIGLAs. 10 casos de treino em 10 SIGLAs.")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--e2",type=Path)
    p.add_argument("--e3",type=Path)
    p.add_argument("--saida",type=Path,default=Path("saida_demo"))
    args = p.parse_args()
    if bool(args.e2)!=bool(args.e3):
        p.error("Forneça ambos os arquivos ou nenhum.")
    if args.e2:
        if args.saida==Path("saida_demo"):
            p.error("Escolha um diretório privado novo com --saida.")
        tipos = {col:"string" for col in CHAVE}
        entradas = (pd.read_csv(args.e2,dtype=tipos),pd.read_excel(args.e3,dtype=tipos))
    else:
        entradas = exemplo()
    executar(*entradas,args.saida)
