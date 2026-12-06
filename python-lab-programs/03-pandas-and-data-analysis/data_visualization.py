"""
Pandas + seaborn - plotting with the "split by X" pattern (Part 3.7).
Requires churn.csv in the working directory.
"""
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

df = pd.read_csv('churn.csv', index_col=0, na_values=['?', '??', '????'])

# COUNT of records per category, split by a second category
sns.countplot(x='Contract', hue='Churn', data=df)
plt.title('Customer count by Contract, split by Churn')
plt.show()

# NUMERIC value across categories, split by a second category -> boxplot
sns.boxplot(x='Contract', y='tenure', hue='Churn', data=df)
plt.show()

# NUMERIC value across categories, split by a second category -> barplot (mean)
sns.barplot(x='PaymentMethod', y='TotalCharges', hue='Churn', data=df)
plt.xticks(rotation=45)
plt.show()

# Simple frequency count of one column (no split)
print(df['InternetService'].value_counts())

# Correlation between numeric columns
numeric = df[['tenure', 'MonthlyCharges', 'TotalCharges']].apply(pd.to_numeric, errors='coerce')
sns.heatmap(numeric.corr(), annot=True, cmap='coolwarm')
plt.show()
