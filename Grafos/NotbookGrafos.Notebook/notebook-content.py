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
# META       "environmentId": "0b565167-6b56-a370-42fa-0f9e3f2448e6",
# META       "workspaceId": "00000000-0000-0000-0000-000000000000"
# META     }
# META   }
# META }

# CELL ********************

df = spark.sql("SELECT * FROM laboratorio.nodos LIMIT 1000")
display(df)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

from sedona.sql.functions import ST_Point

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

import pandas as pd
# Load data into pandas DataFrame from "/lakehouse/default/Files/nodos.csv"
df = pd.read_csv("/lakehouse/default/Files/nodos.csv")
display(df)


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

import geopandas as gpd
import sedona
#from sedona.sql.functions import ST_Point
import networkx as nx
from shapely.geometry import LineString, Point



# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
