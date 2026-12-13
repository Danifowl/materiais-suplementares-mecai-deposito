"""Reconstituição dos pares intencionais. Não infere as escolhas da autora."""

import argparse
from pathlib import Path
from random import Random

import pandas as pd


CHAVE = ["SIGLA", "JOB_NAME"]
COLUNA_GRUPO = "C2_SEM_REGRA_11_K6"
SEMENTE_PRE_SELECAO = 20261031
SEMENTE_APRESENTACAO = 20261102

# Numero de candidatas por classe de referencia e grupo C2.
COTAS_POR_CLASSE = {
    0: {2: 4, 5: 1},
    1: {2: 2, 1: 1, 3: 1, 5: 1},
    2: {1: 1, 3: 1, 0: 1, 4: 1, 5: 1},
    3: {1: 1, 3: 1, 0: 1, 4: 1, 5: 1},
    4: {4: 2, 3: 1, 5: 1, 0: 1},
}

# Pares escolhidos intencionalmente e registrados no controle da consulta.
PARES_ESCOLHIDOS = {
    0: ("E2-01", "E2-05"),
    1: ("E2-07", "E2-09"),
    2: ("E2-11", "E2-15"),
    3: ("E2-16", "E2-17"),
    4: ("E2-21", "E2-24"),
}


def carregar_rotinas(base_e2: Path, agrupamentos_e2: Path) -> pd.DataFrame:
    tipos = {"SIGLA": "string", "JOB_NAME": "string", "CLASS": "int64"}
    base = pd.read_csv(base_e2, usecols=[*CHAVE, "CLASS"], dtype=tipos)
    perfis = pd.read_excel(
        agrupamentos_e2,
        sheet_name="rotinas_clusters",
        usecols=[*CHAVE, "CLASS", "PARTICAO_E2", COLUNA_GRUPO],
        dtype=tipos,
    )
    rotinas = base.merge(perfis, on=CHAVE, validate="one_to_one", suffixes=("", "_PERFIL"))
    if len(rotinas) != len(base) or len(rotinas) != len(perfis):
        raise ValueError("A base consolidada e a planilha devem conter as mesmas rotinas.")
    if rotinas[CHAVE].isna().any().any():
        raise ValueError("Ha rotinas sem SIGLA ou JOB_NAME.")
    if not rotinas["CLASS"].eq(rotinas["CLASS_PERFIL"]).all():
        raise ValueError("As classes da base E2 divergem da planilha de agrupamentos.")
    return rotinas.sort_values(CHAVE)


def pre_selecionar_candidatas(rotinas: pd.DataFrame) -> pd.DataFrame:
    gerador = Random(SEMENTE_PRE_SELECAO)
    siglas_usadas = set()
    candidatas = []

    for classe, cotas in COTAS_POR_CLASSE.items():
        for grupo, quantidade in cotas.items():
            estrato = rotinas.loc[rotinas["CLASS"].eq(classe) & rotinas[COLUNA_GRUPO].eq(grupo)]
            for _ in range(quantidade):
                elegiveis = estrato.loc[~estrato["SIGLA"].isin(siglas_usadas)]
                if elegiveis.empty:
                    raise ValueError(f"Cota inviavel para a classe {classe} e o grupo C2 {grupo}.")
                candidata = elegiveis.iloc[gerador.randrange(len(elegiveis))]
                candidatas.append(candidata)
                siglas_usadas.add(candidata["SIGLA"])

    resultado = pd.DataFrame(candidatas).reset_index(drop=True)
    resultado["CODIGO_E2"] = [f"E2-{i:02d}" for i in range(1, len(resultado) + 1)]
    return resultado


def selecionar_amostra(candidatas: pd.DataFrame) -> pd.DataFrame:
    treino = candidatas.loc[candidatas["PARTICAO_E2"].eq("treino")].set_index("CODIGO_E2")
    codigos = []
    for classe, par in PARES_ESCOLHIDOS.items():
        if not set(par).issubset(treino.index):
            raise ValueError(f"O par registrado para a classe {classe} deve pertencer ao treino.")
        rotinas_par = treino.loc[list(par)]
        if not rotinas_par["CLASS"].eq(classe).all() or rotinas_par[COLUNA_GRUPO].nunique() != 2:
            raise ValueError(f"O par da classe {classe} deve reunir dois grupos C2 distintos.")
        codigos.extend(par)

    Random(SEMENTE_APRESENTACAO).shuffle(codigos)
    amostra = treino.loc[codigos].reset_index()
    amostra.insert(0, "CODIGO_AMOSTRA", [f"AM-{i:02d}" for i in range(1, len(amostra) + 1)])
    return amostra


def main() -> None:
    parser = argparse.ArgumentParser(description="Reconstituir a amostra da consulta do E2.")
    parser.add_argument("base_e2", type=Path, help="CSV consolidado do E2")
    parser.add_argument("agrupamentos_e2", type=Path, help="Excel com a aba rotinas_clusters")
    parser.add_argument("saida", type=Path, help="CSV de saida com os codigos e classes")
    args = parser.parse_args()

    rotinas = carregar_rotinas(args.base_e2, args.agrupamentos_e2)
    candidatas = pre_selecionar_candidatas(rotinas)
    amostra = selecionar_amostra(candidatas)
    amostra[["CODIGO_AMOSTRA", "CODIGO_E2", "CLASS"]].to_csv(args.saida, index=False, mode="x")


if __name__ == "__main__":
    main()
