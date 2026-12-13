"""Execução de C2 adaptada do notebook original."""
import itertools
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score, davies_bouldin_score, silhouette_score
from threadpoolctl import threadpool_limits

VALORES_K = range(2,9)
SEMENTES = [42,43,44]
N_INIT_KMEANS = 5
MAX_ITER = 200
AMOSTRA_SILHUETA = 1500

def agrupar(matriz):
    matrizes = {'C2_SEM_REGRA_11': matriz}
    with threadpool_limits(limits=1):
        REGISTROS = []
        TAMANHOS = []
        ROTULOS_CLUSTER = {}


        for cenario, Z in matrizes.items():
            for k in VALORES_K:
                execucoes=[]
                for semente in SEMENTES:
                    km = KMeans(n_clusters=k, random_state=semente,
                                n_init=N_INIT_KMEANS, max_iter=MAX_ITER,
                                algorithm='lloyd')
                    labels = km.fit_predict(Z)
                    execucoes.append((float(km.inertia_), semente, labels, km))
                execucoes.sort(key=lambda x:x[0])
                melhor = execucoes[0]
                labels = melhor[2]
                pares = [adjusted_rand_score(a[2],b[2])
                         for a,b in itertools.combinations(execucoes,2)]
                counts = np.bincount(labels, minlength=k)
                sil = silhouette_score(Z,labels,sample_size=min(AMOSTRA_SILHUETA,len(Z)),
                                       random_state=42)
                db = davies_bouldin_score(Z,labels)
                REGISTROS.append({
                    'CENARIO':cenario, 'K':k, 'SILHUETA_AMOSTRA':float(sil),
                    'DAVIES_BOULDIN':float(db), 'INERCIA':melhor[0],
                    'ESTABILIDADE_ARI_MEDIA':float(np.mean(pares)),
                    'ESTABILIDADE_ARI_MIN':float(np.min(pares)),
                    'GRUPO_MENOR_N':int(counts.min()),
                    'GRUPO_MENOR_PCT':float(counts.min()/len(labels)*100),
                    'GRUPO_MAIOR_PCT':float(counts.max()/len(labels)*100),
                    'SEMENTE_SOLUCAO':int(melhor[1]),
                    'N_INICIALIZACOES':len(SEMENTES),
                })
                for grupo,qtde in enumerate(counts):
                    TAMANHOS.append({'CENARIO':cenario,'K':k,'GRUPO':grupo,
                                     'N_ROTINAS':int(qtde),'PCT_ROTINAS':100*qtde/len(labels)})
                ROTULOS_CLUSTER[(cenario,k)] = labels
                
                print(f'{cenario:16} k={k} sil={sil:.3f} ARI_sementes={np.mean(pares):.3f}'
                      f' menor_grupo={counts.min()/len(labels):.1%}')

        METRICAS = pd.DataFrame(REGISTROS)
        TAMANHOS_DF = pd.DataFrame(TAMANHOS)

    return METRICAS, TAMANHOS_DF, ROTULOS_CLUSTER[('C2_SEM_REGRA_11',6)]

