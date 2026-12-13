"""Representação C2 da base consolidada, sem a classe no ajuste."""
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

ATRIBUTOS_REGRA = ['EXECUTOU_SMF', 'CADASTRO_CTM', 'PLANEJADA', 'CRITICIDADE']
CATEGORICOS = ['BIBLIOTECA', 'CRITICIDADE', 'CALENDARIO']
BINARIOS = ['EXECUTOU_SMF', 'EH_PROC', 'CADASTRO_CTM', 'PLANEJADA',
            'LE_ARQ_OUTRA_SIGLA', 'OUTROS_LEEM_ARQ_DELE']
CONTAGENS = ['QTD_COND_ENT', 'QTD_COND_SAI', 'QTDA_STEPS',
            'MIPS_MENSAL', 'QTD_SIGLAS_LEEM_DELE', 'QTD_JOBS_LEEM_DELE']
ATRIBUTOS_C1 = [
    'BIBLIOTECA', 'EXECUTOU_SMF', 'EH_PROC', 'CADASTRO_CTM',
    'CRITICIDADE', 'PLANEJADA', 'CALENDARIO', 'QTD_COND_ENT',
    'QTD_COND_SAI', 'QTDA_STEPS', 'MIPS_MENSAL',
    'LE_ARQ_OUTRA_SIGLA', 'OUTROS_LEEM_ARQ_DELE',
    'QTD_SIGLAS_LEEM_DELE', 'QTD_JOBS_LEEM_DELE'
]
ATRIBUTOS_C2 = [a for a in ATRIBUTOS_C1 if a not in ATRIBUTOS_REGRA]

def preparar_matriz(df, atributos):
    cats = [a for a in CATEGORICOS if a in atributos]
    bins = [a for a in BINARIOS if a in atributos]
    nums = [a for a in CONTAGENS if a in atributos]
    X = df[atributos].copy()
    for col in cats:
        X[col] = X[col].astype('string').fillna('SEM_INFORMACAO').astype(str)
        X.loc[X[col].str.strip().eq(''), col] = 'SEM_INFORMACAO'
    for col in nums:
        X[col] = np.log1p(X[col])
    preparador = ColumnTransformer(
        transformers=[
            ('categoricas', OneHotEncoder(handle_unknown='ignore', sparse_output=False), cats),
            ('binarias', SimpleImputer(strategy='most_frequent'), bins),
            ('contagens', Pipeline([
                ('imputacao', SimpleImputer(strategy='median')),
                ('escala', StandardScaler())
            ]), nums)
        ], remainder='drop', sparse_threshold=0
    )
    Z = preparador.fit_transform(X)
    Z = np.asarray(Z, dtype=np.float64)
    if not np.isfinite(Z).all():
        raise ValueError('Matriz final contém valores não finitos.')
    return Z, preparador


def preparar(base):
    base = base.copy()
    chave = ['SIGLA','JOB_NAME']
    if base[chave].isna().any().any() or base.duplicated(chave).any():
        raise ValueError("Cada rotina precisa de uma chave única e completa.")
    for col in ATRIBUTOS_C2:
        if col in CATEGORICOS:
            continue
        v = pd.to_numeric(base[col], errors='raise')
        if v.dropna().empty or not np.isfinite(v.dropna()).all() or (v < 0).any():
            raise ValueError(f"Valores inválidos em {col}")
        if col in BINARIOS and not v.dropna().isin([0,1]).all():
            raise ValueError(f"Indicador inválido em {col}")
        base[col] = v.astype(float)
    return preparar_matriz(base, ATRIBUTOS_C2)[0]

