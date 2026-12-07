"""Generate a fully synthetic dataset with the schema expected by the notebook.

The generated records do not reproduce the institution used in the paper. They
exist only to demonstrate the execution of the public pipeline.
"""

from __future__ import annotations

import argparse
import csv
import random
from pathlib import Path


FIELDS = [
    "DATE",
    "SIGLA",
    "JOB_NAME",
    "NOME_PROC",
    "BIBLIOTECA",
    "EXECUTOU_SMF",
    "EH_PROC",
    "CADASTRO_CTM",
    "CRITICIDADE",
    "PLANEJADA",
    "MOTIVO_NAO_PLANEJADA",
    "CALENDARIO",
    "QTD_COND_ENT",
    "QTD_COND_SAI",
    "QTDA_STEPS",
    "MIPS_MENSAL",
]


def choose_class(rng: random.Random) -> int:
    return rng.choices([0, 1, 2, 3, 4], weights=[1.1, 1.4, 54.0, 28.0, 15.5])[0]


def class_attributes(class_id: int, rng: random.Random) -> tuple[str, str, str, str]:
    if class_id == 0:
        return "N", "N", "N", "B"
    if class_id == 1:
        return "N", "S", rng.choice(["S", "N"]), "B"
    if class_id == 2:
        return "S", "S", "S", rng.choice(["M", "B"])
    if class_id == 3:
        return "S", "S", "S", "A"
    cadastro, planejada = rng.choice([("N", "N"), ("N", "S"), ("S", "N")])
    return "S", cadastro, planejada, rng.choice(["A", "M", "B"])


def generate_row(index: int, rng: random.Random) -> dict[str, object]:
    class_id = choose_class(rng)
    executou, cadastro, planejada, criticidade = class_attributes(class_id, rng)
    return {
        "DATE": "2026-01-01",
        "SIGLA": rng.choice(["SYS_A", "SYS_B", "SYS_C", "SYS_D"]),
        "JOB_NAME": f"SYN_JOB_{index:06d}",
        "NOME_PROC": f"SYN_PROC_{rng.randrange(1, 801):04d}",
        "BIBLIOTECA": rng.choice(["LIB_A", "LIB_B", "LIB_C"]),
        "EXECUTOU_SMF": executou,
        "EH_PROC": rng.choice(["S", "N"]),
        "CADASTRO_CTM": cadastro,
        "CRITICIDADE": criticidade,
        "PLANEJADA": planejada,
        "MOTIVO_NAO_PLANEJADA": "OK" if planejada == "S" else "SYNTHETIC_REASON",
        "CALENDARIO": rng.choice(["ALLDAYS", "WEEKDAYS", "MONTHLY"]),
        "QTD_COND_ENT": rng.randrange(0, 6),
        "QTD_COND_SAI": rng.randrange(0, 6),
        "QTDA_STEPS": rng.randrange(1, 16),
        "MIPS_MENSAL": round(rng.random() * 250.0, 3),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--rows", type=int, default=2500)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).resolve().parents[1] / "data" / "synthetic_mainframe_jobs.csv",
    )
    args = parser.parse_args()

    args.output.parent.mkdir(parents=True, exist_ok=True)
    rng = random.Random(args.seed)
    with args.output.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS)
        writer.writeheader()
        for index in range(args.rows):
            writer.writerow(generate_row(index, rng))
    print(f"Generated {args.rows} synthetic rows at {args.output}")


if __name__ == "__main__":
    main()
