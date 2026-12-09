# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "5bc7f663-144f-4f34-abad-445d4bf56bc2",
# META       "default_lakehouse_name": "balances",
# META       "default_lakehouse_workspace_id": "254ab0f9-aaaa-4621-a02b-93ba03ab9581",
# META       "known_lakehouses": [
# META         {
# META           "id": "5bc7f663-144f-4f34-abad-445d4bf56bc2"
# META         }
# META       ]
# META     },
# META     "environment": {
# META       "environmentId": "acec3b91-0b94-b733-4359-3e1932012c73",
# META       "workspaceId": "00000000-0000-0000-0000-000000000000"
# META     }
# META   }
# META }

# CELL ********************

pip install google-cloud-bigquery

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

pip install ydata-profiling[pyspark]

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

from ydata_profiling import ProfileReport


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

from pyspark.sql import SparkSession
from google.auth import credentials
from google.oauth2 import service_account

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# Ruta al archivo JSON de tus credenciales
key_path = '/lakehouse/default/Files/data/prj-sa-cegad-sandbox-atenea-f154690175d0.json'

# Cargar las credenciales desde el archivo JSON
creds = service_account.Credentials.from_service_account_file(key_path)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************


# Inicializa una sesión de Spark
spark = SparkSession.builder \
    .appName('BigQuery-PySpark') \
    .config('spark.jars.packages', 'com.google.cloud.spark:spark-bigquery-with-dependencies_2.12:0.29.0') \
    .getOrCreate()

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# Lee la tabla de BigQuery
table_full_id = 'prj-sa-cegad-sandbox-atenea:balances_neptuno.deliveryBalancesBranchDailyNeptuno'
df = spark.read.format('bigquery') \
    .option('table', table_full_id) \
    .option("credentialsFile", key_path) \
    .load()

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

Files/data/prj-sa-cegad-sandbox-atenea-f154690175d0.json



table='prj-sa-cegad-sandbox-atenea:balances_neptuno.deliveryBalancesBranchDailyNeptuno'
spark.read.format("bigquery") \
  .option("table", table) \
  .option("project", "prj-sa-cegad-sandbox-atenea") \
  .option("parentProject", "prj-sa-cegad-sandbox-atenea") \
  .load()

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

table = "bigquery-public-data.samples.shakespeare"
df = spark.read.format("bigquery").option("table",table).load()
df.show()
df.printSchema()
df.createOrReplaceTempView("words")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# 
# #### Ejecutar la celda siguiente para instalar los paquetes necesarios para Copilot


# CELL ********************

print(f'{prj-sa-cegad-sandbox-atenea}:{balances_neptuno}.{deliveryBalancesBranchDailyNeptuno}')

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# Parámetros de la tabla de BigQuery
project_id = 'prj-sa-cegad-sandbox-atenea'
dataset_id = 'balances_neptuno'
table_id = 'deliveryBalancesBranchDailyNeptuno'
table_full_id = 'prj-sa-cegad-sandbox-atenea:balances_neptuno.deliveryBalancesBranchDailyNeptuno'

# Lee la tabla de BigQuery
df = spark.read.format('bigquery') \
    .option('table', table_full_id) \
    .load()


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# Inicializa una sesión de Spark
spark = SparkSession.builder \
    .appName('BigQuery-PySpark') \
    .config('spark.jars.packages', 'com.google.cloud.spark:spark-bigquery-with-dependencies_2.12:0.29.0') \
    .getOrCreate()

# Parámetros de la tabla de BigQuery
project_id = 'tu-proyecto-id'
dataset_id = 'tu-dataset-id'
table_id = 'tu-tabla-id'
table_full_id = f'{project_id}:{dataset_id}.{table_id}'

# Lee la tabla de BigQuery
df = spark.read.format('bigquery') \
    .option('table', table_full_id) \
    .load()

# Muestra las primeras filas del DataFrame
df.show()

# Opcional: Si deseas realizar alguna operación sobre el DataFrame
# df.filter(df['columna'] > valor).show()

# Cierra la sesión de Spark
spark.stop()

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************


#Ejecutar esta celda para instalar los paquetes necesarios para Copilot
%pip install https://aka.ms/chat_magics-0.0.0-py3-none-any.whl
%load_ext chat_magics


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# Welcome to your new notebook
# Type here in the cell editor to add code!


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

import pandas
import tensorflow

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df=spark.sql("SELECT * FROM balances.balances")
display(df)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

pdf.info

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

display(df['diaGas',
 'branch_id',
 'branch_name',
 'branch_code'].where(df['branch_name']!='K37').orderBy("diaGas"))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

print(df.distinct().count())

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

productSales = df.select('diaGas', 'branch_code','deltaVn').groupBy('diaGas', 'branch_code').sum()
display(productSales)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

sel=df.select('diaGas', 'branch_code','deltaVn').groupBy('diaGas', 'branch_code').sum()
display(sel)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

pdf=df.toPandas()

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

from pyspark.sql.functions import *

yearlySales = df.select(year(col("diaGas")).alias("Year")).groupBy("Year").count().orderBy("Year")
display(yearlySales)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

from pyspark.sql.functions import *

yearlySales = df.select(month(col("diaGas")).alias("Month")).groupBy("Month").count().orderBy("Month")
display(yearlySales)
#revisar que se puede hacer con datetime. Hay un indice ordinal df spark

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df.

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

pdf.head()

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

from pyspark.sql.functions import *

## Create Year and Month columns
t_df = df.withColumn("Year", year(col("diaGas"))).withColumn("Month", month(col("Diagas"))).withColumn("DayOfWeek", dayofweek(col("Diagas")))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

## Create Year and Month columns
r=t_df.withColumn("DayOfMonth", dayofmonth(col("diaGas")))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

display(r)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

display(t_df)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

r.write.mode("overwrite").parquet('Files/transformed_data/balances')
print ("Transformed data saved!")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************



# Create the new FirstName and LastName fields
transformed_df = transformed_df.withColumn("FirstName", split(col("CustomerName"), " ").getItem(0)).withColumn("LastName", split(col("CustomerName"), " ").getItem(1))

# Filter and reorder columns
transformed_df = transformed_df["SalesOrderNumber", "SalesOrderLineNumber", "OrderDate", "Year", "Month", "FirstName", "LastName", "Email", "Item", "Quantity", "UnitPrice", "Tax"]

# Display the first five orders
display(transformed_df.limit(5))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

balances_df.write.partitionBy("Year","Month").mode("overwrite").parquet("Files/partitioned_data")
print ("Transformed data saved!")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

balances_df_2019 = spark.read.format("parquet").load("Files/partitioned_data/Year=2020/Month=1")
display(balances_df_2019)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# Create a new table
balances_df_2019.write.format("delta").saveAsTable("balances_2019")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# Get the table description
spark.sql("DESCRIBE EXTENDED balances_2019").show(truncate=False)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df = spark.sql("SELECT * FROM balances.balances_2019 LIMIT 1000")
display(df)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# <mark>Revisar Pandas API on Spark</mark>
# 
# https://spark.apache.org/docs/latest/api/python/getting_started/quickstart_ps.html

# CELL ********************

abfss://254ab0f9-aaaa-4621-a02b-93ba03ab9581@onelake.dfs.fabric.microsoft.com/5bc7f663-144f-4f34-abad-445d4bf56bc2/Files/partitioned_data

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

balances_df_2019 = spark.read.format("parquet").load("Files/partitioned_data/Year=2020/Month=1")
display(balances_df_2019)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

balances_df_2019.write.format("delta").saveAsTable("balances_2019")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

balances_df_2019.write.format("delta").saveAsTable("balances_2019_ext",
path="abfss://254ab0f9-aaaa-4621-a02b-93ba03ab9581@onelake.dfs.fabric.microsoft.com/5bc7f663-144f-4f34-abad-445d4bf56bc2/Files/external")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC 
# MAGIC DESCRIBE FORMATTED balances_2019_ext;

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC 
# MAGIC DESCRIBE FORMATTED balances;

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# https://learn.microsoft.com/es-es/power-bi/fundamentals/fabric-get-started

# CELL ********************

# MAGIC %%sql
# MAGIC 
# MAGIC DROP TABLE balances_2019_ext


# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

from notebookutils import mssparkutils
from pyspark.sql.types import *
from pyspark.sql.functions import *

# Create a folder
inputPath = 'Files/data/'
mssparkutils.fs.mkdirs(inputPath)

# Create a stream that reads data from the folder, using a JSON schema
jsonSchema = StructType([
StructField("device", StringType(), False),
StructField("status", StringType(), False)
])
iotstream = spark.readStream.schema(jsonSchema).option("maxFilesPerTrigger", 1).json(inputPath)

# Write some event data to the folder
device_data = '''{"device":"Dev1","status":"ok"}
{"device":"Dev1","status":"ok"}
{"device":"Dev1","status":"ok"}
{"device":"Dev2","status":"error"}
{"device":"Dev1","status":"ok"}
{"device":"Dev1","status":"error"}
{"device":"Dev2","status":"ok"}
{"device":"Dev2","status":"error"}
{"device":"Dev1","status":"ok"}'''
mssparkutils.fs.put(inputPath + "data.txt", device_data, True)
print("Source stream created...")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# Write the stream to a delta table
delta_stream_table_path = 'Tables/iotdevicedata'
checkpointpath = 'Files/delta/checkpoint'
deltastream = iotstream.writeStream.format("delta").option("checkpointLocation", checkpointpath).start(delta_stream_table_path)
print("Streaming to delta sink...")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC 
# MAGIC SELECT * FROM IotDeviceData;

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# Add more data to the source stream
more_data = '''{"device":"Dev1","status":"ok"}
{"device":"Dev1","status":"ok"}
{"device":"Dev1","status":"ok"}
{"device":"Dev1","status":"ok"}
{"device":"Dev1","status":"error"}
{"device":"Dev2","status":"error"}
{"device":"Dev1","status":"ok"}'''

mssparkutils.fs.put(inputPath + "more-data.txt", more_data, True)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC 
# MAGIC SELECT * FROM IotDeviceData;

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

deltastream.stop()

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# Use the 2 magic commands below to reload the modules if your module has updates during the current session. You only need to run the commands once.
# %load_ext autoreload
# %autoreload 2

import env.reguladores-pyspark as reguladores-pyspark
# Now use the exported members from this module with identifier: `reguladores-pyspark`
dir(reguladores-pyspark)


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# Use the 2 magic commands below to reload the modules if your module has updates during the current session. You only need to run the commands once.
# %load_ext autoreload
# %autoreload 2

import env.reguladores-pyspark as reguladores-pyspark
# Now use the exported members from this module with identifier: `reguladores-pyspark`
dir(reguladores-pyspark)


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# Use the 2 magic commands below to reload the modules if your module has updates during the current session. You only need to run the commands once.
# %load_ext autoreload
# %autoreload 2

import env.reguladores-pyspark as reguladores-pyspark
# Now use the exported members from this module with identifier: `reguladores-pyspark`
dir(reguladores-pyspark)


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
