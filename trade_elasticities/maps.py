import pandas as pd
import geopandas as gpd
import matplotlib.pyplot as plt
from pathlib import Path

######## Setting the directories ########
project_root = Path(__file__).resolve().parents[1]
data_raw = project_root / 'data' / 'raw'
data_processed = project_root / 'data' / 'processed'
data_interim = project_root / 'data' / 'interim'
references = project_root / 'references'
shapes = references / 'shapes'
maps = project_root / 'maps'

######## Loading the data ########
df_categs = pd.read_excel(data_processed / 'uf_categs.xlsx')
df_categs_value = pd.read_excel(data_processed / 'uf_categs_value.xlsx')

######## Loading the shapefile ########
df_map = gpd.read_file(shapes / 'BR_UF_2024.shp')

######## Filtering dataframes ########
df_categs_high = df_categs[df_categs['cluster'].isin([1])].reset_index(drop=True)
df_categs_value_high = df_categs_value[df_categs_value['cluster'].isin([1])].reset_index(drop=True)

####### Merging with the map ########
df_map_categs = df_map.merge(df_categs_high, left_on='NM_UF', right_on='uf', how='left')
df_map_categs = df_map_categs.fillna(1e-10)
df_map_categs_value = df_map.merge(df_categs_value_high, left_on='NM_UF', right_on='uf', how='left')
df_map_categs_value = df_map_categs_value.fillna(1e-10)

######## Plotting the maps ########
fig, ax = plt.subplots(1, 2, figsize=(20, 10), dpi=600)  # Aumenta o tamanho e definição
df_map_categs_value.plot(
    column='total_value',
    cmap='cividis',
    linewidth=0.8,
    ax=ax[0],
    edgecolor='0.8',
    legend=True,
    legend_kwds={
        'shrink': 0.5,
        'label': 'Bilhões de US$ FOB'
    }
)
df_map_categs_value.plot(
    column='rel',
    cmap='cividis',
    linewidth=0.8,
    ax=ax[1],
    edgecolor='0.8',
    legend=True,
    legend_kwds={'shrink': 0.5,
                 'label': 'Participação no total exportado pela UF (%)'}
)
ax[0].set_axis_off()
ax[1].set_axis_off()
plt.tight_layout()
plt.show()
fig.savefig(maps / 'map_exports_value_high.png', dpi=600, bbox_inches='tight')  # Salva com alta definição
