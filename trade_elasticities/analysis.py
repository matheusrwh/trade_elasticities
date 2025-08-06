import pandas as pd
from pathlib import Path

######## Setting the directories ########
project_root = Path(__file__).resolve().parents[1]
data_raw = project_root / 'data' / 'raw'
data_processed = project_root / 'data' / 'processed'
data_interim = project_root / 'data' / 'interim'
references = project_root / 'references'

######## Loading the data ########
df_exps_clustered = pd.read_excel(data_interim / 'df_exps_clustered.xlsx')

######## Grouping at Brazil level ########
br_categs = df_exps_clustered.groupby('cluster')['sh6'].nunique().reset_index(name='unique_sh6')
br_categs['rel'] = br_categs['unique_sh6'] / br_categs['unique_sh6'].sum()
br_categs = br_categs.sort_values(by='cluster', ascending=True)
print(br_categs['unique_sh6'].sum())

br_categs_value = df_exps_clustered.groupby('cluster')['valor_fob'].sum().reset_index(name='total_value')
br_categs_value['rel'] = br_categs_value['total_value'] / br_categs_value['total_value'].sum()
br_categs_value = br_categs_value.sort_values(by='cluster', ascending=True)

######## Grouping at UFs level ########
uf_categs = df_exps_clustered.groupby(['uf', 'cluster'])['sh6'].nunique().reset_index(name='unique_sh6')
uf_categs['rel'] = uf_categs['unique_sh6'] / uf_categs.groupby('uf')['unique_sh6'].transform('sum')
uf_categs = uf_categs.sort_values(by=['uf', 'cluster'], ascending=True)

uf_categs_value = df_exps_clustered.groupby(['uf', 'cluster'])['valor_fob'].sum().reset_index(name='total_value')
uf_categs_value['rel'] = uf_categs_value['total_value'] / uf_categs_value.groupby('uf')['total_value'].transform('sum')
uf_categs_value = uf_categs_value.sort_values(by=['uf', 'cluster'], ascending=True)

######## Creating a mapping from cluster to categoria ########
cluster_to_categoria = dict(zip(df_exps_clustered['cluster'], df_exps_clustered['categoria']))
br_categs['categoria'] = br_categs['cluster'].map(cluster_to_categoria)
br_categs_value['categoria'] = br_categs_value['cluster'].map(cluster_to_categoria)
uf_categs['categoria'] = uf_categs['cluster'].map(cluster_to_categoria)
uf_categs_value['categoria'] = uf_categs_value['cluster'].map(cluster_to_categoria)

######## Saving the results ########
br_categs.to_excel(data_processed / 'br_categs.xlsx', index=False)
br_categs_value.to_excel(data_processed / 'br_categs_value.xlsx', index=False)
uf_categs.to_excel(data_processed / 'uf_categs.xlsx', index=False)
uf_categs_value.to_excel(data_processed / 'uf_categs_value.xlsx', index=False)
