"""
Pandas - loading data and basic information (Part 3.1 - 3.2).
Requires churn.csv in the working directory.
"""
import numpy as np
import pandas as pd

# Basic load, customerID (column 0) kept as the index
df = pd.read_csv('churn.csv', index_col=0)

# If missing values use symbols other than blank cells, list them in na_values
df = pd.read_csv('churn.csv', index_col=0, na_values=['?', '??', '????', 'NA'])

# Basic information
print(df.head())      # first 5 rows
print(df.tail())      # last 5 rows
print(df.shape)       # (rows, columns)
print(df.dtypes)      # data type of every column
print(df.info())      # column names, non-null counts, dtypes, memory
print(df.describe())  # mean / std / min / quartiles / max for numeric columns
print(df.columns)     # list of column names
print(df.index)       # the index
