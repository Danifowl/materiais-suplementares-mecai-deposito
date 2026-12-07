"""Confere as cinco configurações XGBoost do E4 no teste comum."""

import csv
from math import isclose
from pathlib import Path

RESULTADOS = Path(__file__).resolve().parents[1] / "resultados" / "e4"
CONFIGURACOES = (
    ("classificadores", "E4-A", "8 originais sem regra", "E4-A (8)"),
    ("ga", "E4-A", "GA E4-A", "E4-A (GA, 4)"),
    ("classificadores", "E4-B", "8 originais sem regra", "E4-B (8)"),
    ("classificadores", "E4-B", "12 enriquecidos sem regra", "E4-B (12)"),
    ("ga", "E4-B", "GA E4-B", "E4-B (GA, 6)"),
)
CLASSES = range(5)
TESTE_COMUM = "E2_reservado_6000"


def registros(nome, cenario, configuracao):
    with (RESULTADOS / nome).open(encoding="utf-8", newline="") as tabela:
        return [
            linha
            for linha in csv.DictReader(tabela)
            if linha["AVALIACAO"] == cenario
            and linha.get("CONJUNTO", linha.get("SUBCONJUNTO")) == configuracao
            and linha["MODELO"] == "XGBoost"
            and linha["TESTE"] == TESTE_COMUM
        ]


def calcular(linhas):
    matriz = {
        (int(linha["REAL"]), int(linha["PREVISTA"])): int(linha["N"])
        for linha in linhas
    }
    n = sum(matriz.values())
    if n != 6000 or len(matriz) != 25 or len(linhas) != 25:
        raise ValueError("Matriz incompleta ou duplicada no teste comum.")

    distancias = [0] * len(CLASSES)
    reais = [sum(matriz[i, j] for j in CLASSES) for i in CLASSES]
    previstas = [sum(matriz[i, j] for i in CLASSES) for j in CLASSES]
    for (real, prevista), quantidade in matriz.items():
        distancias[abs(real - prevista)] += quantidade

    mae = sum(d * qtd for d, qtd in enumerate(distancias)) / n
    discordancia_observada = sum(d * d * qtd for d, qtd in enumerate(distancias))
    discordancia_esperada = sum(
        (i - j) ** 2 * reais[i] * previstas[j] / n for i in CLASSES for j in CLASSES
    )
    qwk = 1 - discordancia_observada / discordancia_esperada
    f1_macro = sum(
        2 * matriz[i, i] / (reais[i] + previstas[i]) for i in CLASSES
    ) / len(CLASSES)
    erros_por_classe = [(reais[i] - matriz[i, i]) / reais[i] for i in CLASSES]
    return (mae, qwk, f1_macro), distancias, erros_por_classe


def main():
    for grupo, cenario, configuracao, descricao in CONFIGURACOES:
        nome_matriz = (
            "ga_matrizes.csv" if grupo == "ga" else "classificadores_matrizes_confusao.csv"
        )
        metricas, distancias, erros = calcular(registros(nome_matriz, cenario, configuracao))
        (exportacao,) = registros(f"{grupo}_comparacao_6000.csv", cenario, configuracao)
        campos = ("MAE", "QWK", "F1_MACRO")
        for campo, valor in zip(campos, metricas):
            if not isclose(valor, float(exportacao[campo]), abs_tol=1e-12):
                raise ValueError(f"{descricao}: {campo} diverge da exportação de origem.")
        if sum(distancias[1:]) != int(exportacao["N_ERROS"]):
            raise ValueError(f"{descricao}: contagem de erros divergente.")
        print(descricao)
        print("  " + "  ".join(f"{campo}={valor:.6f}" for campo, valor in zip(campos, metricas)))
        print("  Contagens nas distâncias 0 a 4", distancias)
        print("  Taxas de erro nas classes 0 a 4", "  ".join(f"{p:.2%}" for p in erros))


if __name__ == "__main__":
    main()
