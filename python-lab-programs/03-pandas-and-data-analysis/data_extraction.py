"""
Pandas - extracting rows and columns with iloc / loc, and filtering (Part 3.3, 3.6).
Requires churn.csv in the working directory.
"""
import pandas as pd

df = pd.read_csv('churn.csv', index_col=0, na_values=['?', '??', '????'])

# iloc - positional (0-based)
print(df.iloc[0])          # 1st row
print(df.iloc[-1])         # last row
print(df.iloc[-2:])        # last 2 rows
print(df.iloc[0::2])       # rows at positions 0, 2, 4, 6 ...
print(df.iloc[1:8:2])      # 1st 4 odd-position rows (1, 3, 5, 7)
print(df.iloc[0:3:2])      # 1st 3 rows, step 2 (rows 0 and 2)
print(df.iloc[:, 0:2])     # first 2 columns
print(df.iloc[-2:, 0:3])   # first 3 columns of the last 2 rows

# loc - label based
print(df.loc['8260-NGFNY'])                       # row for one customerID
print(df.loc[['8260-NGFNY', '9318-NKNFC']])       # rows for a list of labels

# Columns
print(df['tenure'])                 # one column
print(df.tenure)                    # same, attribute style
print(df[['tenure', 'Contract']])   # two named columns

# Filtering rows by condition (& = and, | = or)
print(df[df['MonthlyCharges'] > 50])
print(df[(df['gender'] == 'Female') & (df['Churn'] == 'Yes')])
