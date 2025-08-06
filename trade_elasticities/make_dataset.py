import pandas as pd
from pathlib import Path

######## Setting the directories ########
project_root = Path(__file__).resolve().parents[1]
data_raw = project_root / 'data' / 'raw'
data_processed = project_root / 'data' / 'processed'
data_interim = project_root / 'data' / 'interim'
references = project_root / 'references'

######## Loading the data #########
df_elasticities = pd.read_excel(references / 'elasticities.xlsx')
df_exps = pd.read_excel(data_raw / 'exps_eua_2024.xlsx')

df_exps = df_exps.rename(columns={'Ano': 'ano', 'Países': 'país',
                                  'UF do Produto': 'uf', 'Código SH6': 'sh6',
                                  'Descrição SH6': 'sh6_nome', 'Valor US$ FOB': 'valor_fob'})

df_elasticities = df_elasticities[['HS6', 'epsilon']]
df_elasticities = df_elasticities.rename(columns={'HS6': 'sh6', 'epsilon': 'elast'})

######## Merging the datasets #########
df_elasticities['sh6'] = df_elasticities['sh6'].astype(int)
df_exps['sh6'] = df_exps['sh6'].astype(int)
df_merged = df_exps.merge(df_elasticities, on='sh6', how='left')

######## Getting the exact or nearest elasticity #########
def get_nearest_elast(sh6_code, sh6_list, elast_list):
    # Return the nearest elasticity for a given SH6 code
    idx = (abs(sh6_list - sh6_code)).argmin()
    return elast_list[idx]

sh6_array = df_elasticities['sh6'].values
elast_array = df_elasticities['elast'].values

def get_elast_or_nearest(sh6):
    # If there is an exact match, return the elasticity
    if sh6 in df_elasticities['sh6'].values:
        return df_elasticities.loc[df_elasticities['sh6'] == sh6, 'elast'].values[0]
    # Otherwise, return the elasticity of the nearest code
    return get_nearest_elast(sh6, sh6_array, elast_array)

df_merged['elast'] = df_merged['sh6'].apply(get_elast_or_nearest)

# Inverting the sign of the elasticity
df_merged['elast'] = df_merged['elast']*(-1)

######## Saving the merged dataset #########
df_merged.to_excel(data_interim / 'df_exps_elasticities.xlsx', index=False)