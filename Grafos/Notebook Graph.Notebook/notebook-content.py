# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "7c248920-966d-46e6-a34c-d07319231294",
# META       "default_lakehouse_name": "laboratorio",
# META       "default_lakehouse_workspace_id": "254ab0f9-aaaa-4621-a02b-93ba03ab9581",
# META       "known_lakehouses": [
# META         {
# META           "id": "7c248920-966d-46e6-a34c-d07319231294"
# META         }
# META       ]
# META     },
# META     "environment": {
# META       "environmentId": "4a603d44-666f-b5b2-4d87-fbc9c0eb139d",
# META       "workspaceId": "00000000-0000-0000-0000-000000000000"
# META     }
# META   }
# META }

# MARKDOWN ********************

# <div style="width: 100%; clear: both;">
#   <div style="float: left; width: 10%;">
#     <img src="https://www.enagas.es/content/dam/enagas/es/imagenes/logo-enagas.svg" align="left">
#   </div>
#   <div style="float: right; width: 40%;">
#     <p style="margin: 0; padding-top: 22px; text-align:right; font-family: Arial, sans-serif; font-size: 14px; color: #005a9e;"><strong>Grafo del Gasoducto</strong></p>
#     <p style="margin: 0; text-align:right; font-family: Arial, sans-serif; font-size: 14px; color: #005a9e;">The Next Pangea</p>   
#     <p style="margin: 0; text-align:right; font-family: Arial, sans-serif; font-size: 14px; color: #005a9e;">Dirección de Digitalización e Inteligencia Artificial</p>
#     <p style="margin: 0; text-align:right; font-family: Arial, sans-serif; font-size: 12px; color: #005a9e;">Version: 1.0<br>Autor: José Cano Agüero</p>
#   </div>
# </div>
# <div style="width:80%;">&nbsp;</div>


# CELL ********************

import pandas as pd
import numpy as np
import networkx as nx
import matplotlib.pyplot as plt
import seaborn as sns
# import geopandas as gpd
#import pandas_gbq
#from shapely.geometry import LineString, Point
#from netwulf import visualize

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

import geopandas as gpd

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
