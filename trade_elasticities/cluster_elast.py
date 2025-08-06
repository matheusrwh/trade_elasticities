import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
from pathlib import Path
from warnings import filterwarnings

filterwarnings("ignore")

######## Setting the directories ########
project_root = Path(__file__).resolve().parents[1]
data_raw = project_root / 'data' / 'raw'
data_processed = project_root / 'data' / 'processed'
data_interim = project_root / 'data' / 'interim'
references = project_root / 'references'

######## Loading the data #########
df_exps = pd.read_excel(data_interim / 'df_exps_elasticities.xlsx')

######## Clustering the elasticities #########
df_exps['log_elast'] = np.log(df_exps['elast'])
df_exps = df_exps.dropna(subset=['log_elast'])

X = df_exps[['log_elast']]
X = X.values.reshape(-1, 1)

kmeans = KMeans(n_clusters=5, random_state=42, n_init=10)
kmeans.fit(X)

df_exps['cluster'] = kmeans.labels_

centroides = kmeans.cluster_centers_.flatten()
ordem = np.argsort(centroides)
mapa_ordenado = {old: new for new, old in enumerate(ordem)}
df_exps['cluster'] = df_exps['cluster'].map(mapa_ordenado)

# Defining categories based on clusters
categorias = ['baixo', 'médio-baixo', 'médio', 'médio-alto', 'alto']
df_exps['categoria'] = df_exps['cluster'].map(dict(enumerate(categorias)))

df_exps = df_exps.sort_values(by=['cluster', 'valor_fob'], ascending=False)

df_exps.to_excel(data_interim / 'df_exps_clustered.xlsx', index=False)