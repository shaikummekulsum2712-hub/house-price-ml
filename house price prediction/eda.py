import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('housing.csv', encoding='latin-1')

print(df.head())
print(df.info())
print(df.describe())

# missing values
print(df.isnull().sum())

# correlation heatmap
plt.figure(figsize=(10,8))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm")
plt.show()

# price distribution
sns.histplot(df['price'], kde=True)
plt.show()
