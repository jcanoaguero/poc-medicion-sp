# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "jupyter",
# META     "jupyter_kernel_name": "python3.11"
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
# META     }
# META   }
# META }

# CELL ********************

import pandas as pd
# Load the file
df = pd.read_csv('/lakehouse/default/Files/TitanicData.csv')
# Inspect structure: columns, dtypes, first few rows
cols = df.columns.tolist()
dtypes = df.dtypes
head = df.head()
# Summary: missing values, basic statistics
missing = df.isnull().sum()
stats = df.describe(include='all')
(cols, dtypes, head, missing, stats)


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "jupyter_python"
# META }

# CELL ********************

# check top and shape
shape = df.shape
desc = df.describe(include='all')
nulls = df.isnull().sum()
shape, nulls, desc[['Age', 'Survived']]



# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "jupyter_python"
# META }

# CELL ********************

# create age groups
bins = [-1, 9, 19, 39, 59, 120]  # upper inclusive? we'll label accordingly
labels = ['<10', '10-19', '20-39', '40-59', '60+']
df['AgeGroup'] = pd.cut(df['Age'], bins=bins, labels=labels)
# group and calculate survival rate (mean of Survived) and count
group = df.groupby(['AgeGroup', 'Sex', 'Pclass']).agg(total=('Survived','count'), survivors=('Survived','sum'))
group['survival_rate'] = group['survivors'] / group['total']
# reset index to see clear output
group_df = group.reset_index()
# sort by survival_rate descending and then by count descending (optional)
sorted_groups = group_df.sort_values('survival_rate', ascending=False)
group_df, sorted_groups.head(10)



# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "jupyter_python"
# META }

# CELL ********************

# create age groups
bins = [-1, 9, 19, 39, 59, 120]  # upper inclusive? we'll label accordingly
labels = ['<10', '10-19', '20-39', '40-59', '60+']
df['AgeGroup'] = pd.cut(df['Age'], bins=bins, labels=labels)
# group and calculate survival rate (mean of Survived) and count
group = df.groupby(['AgeGroup', 'Sex', 'Pclass']).agg(total=('Survived','count'), survivors=('Survived','sum'))
group['survival_rate'] = group['survivors'] / group['total']
# reset index to see clear output
group_df = group.reset_index()
# sort by survival_rate descending and then by count descending (optional)
sorted_groups = group_df.sort_values('survival_rate', ascending=False)
group_df, sorted_groups.head(10)



# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "jupyter_python"
# META }
