"""
Pandas - missing values and duplicates (Part 3.4 - 3.5).
Requires churn.csv in the working directory.
"""
import pandas as pd

df = pd.read_csv('churn.csv', index_col=0, na_values=['?', '??', '????'])

# Count missing values
print(df.isnull().sum())                        # per column
print(df['MonthlyCharges'].isnull().sum())      # single column
print(df.isnull().any())                        # True/False per column

# Dropping missing values
df_rows = df.dropna()                            # drop rows with ANY NaN
df_cols = df.dropna(axis=1)                      # drop COLUMNS that have any NaN
df_some = df.dropna(subset=['MonthlyCharges'])   # only if NaN in these columns
df_all = df.dropna(how='all')                    # only if ALL values are NaN

# Dropping specific columns / rows (not about NaN)
df_no_gender = df.drop('gender', axis=1)
df_no_two = df.drop(['Contract', 'PaymentMethod'], axis=1)
df_no_first2 = df.drop(df.index[0:2], axis=0)    # drop first 2 rows by position

# Replacing / imputing
df['TotalCharges'].fillna(df['TotalCharges'].median(), inplace=True)     # numeric -> median
df['MonthlyCharges'].fillna(df['MonthlyCharges'].mean(), inplace=True)   # numeric -> mean
# categorical -> most frequent value (mode):
# df['PaymentMethod'].fillna(df['PaymentMethod'].value_counts().index[0], inplace=True)


def fill_all_columns(data):
    """Apply the right strategy to every column automatically (from the notes)."""
    return data.apply(lambda x: x.fillna(x.median()) if x.dtype == 'float'
                      else x.fillna(x.value_counts().index[0]))


# Duplicates
print(df.duplicated())                           # True where a row is a repeat
print(df.duplicated().sum())                     # total number of duplicate rows
print(df.duplicated(subset=['customerID']).sum() if 'customerID' in df.columns else '')
df.drop_duplicates(inplace=True)                 # remove duplicate rows
