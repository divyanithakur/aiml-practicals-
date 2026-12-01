# Save a Titanic CSV as titanic.csv in this folder before running.
import pandas as pd
from sklearn.preprocessing import MinMaxScaler

df = pd.read_csv("titanic.csv")
print("First five rows:")
print(df.head())
print("\nData types:")
print(df.dtypes)
print("\nMissing values before cleaning:")
print(df.isnull().sum())

# Median imputation for numerical columns.
for col in ["Age", "Fare"]:
    if col in df.columns:
        df[col] = df[col].fillna(df[col].median())

# Mode imputation for categorical columns.
for col in ["Embarked", "Sex"]:
    if col in df.columns and df[col].isnull().any():
        df[col] = df[col].fillna(df[col].mode()[0])

# One-hot encoding of categorical variables.
categorical = [c for c in ["Sex", "Embarked"] if c in df.columns]
df = pd.get_dummies(df, columns=categorical, drop_first=True)

# Min-Max normalization of numeric columns.
numeric = [c for c in ["Age", "Fare"] if c in df.columns]
if numeric:
    scaler = MinMaxScaler()
    df[numeric] = scaler.fit_transform(df[numeric])

print("\nMissing values after cleaning:")
print(df.isnull().sum())
print("\nProcessed data:")
print(df.head())
df.to_csv("titanic_preprocessed.csv", index=False)
print("Saved titanic_preprocessed.csv")
