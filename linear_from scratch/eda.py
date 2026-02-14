import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("tested.csv")

print("\nFirst 5 Rows ")
print(df.head())

print("\nDataset Info")
print(df.info())

print("\nStatistical Summary")
print(df.describe())

print("\n===== Missing Values =====")
print(df.isnull().sum())

plt.figure(figsize=(8, 4))
sns.heatmap(df.isnull(), cbar=False)
plt.title("Missing Values Heatmap")
plt.show()

plt.figure(figsize=(5, 4))
sns.countplot(x="Survived", data=df)
plt.title("Survival Count")
plt.show()


df['Survival_Status'] = df['Survived'].map({0: 'No', 1: 'Yes'})

plt.figure(figsize=(6, 4))
sns.countplot(x="Sex", hue="Survival_Status", data=df)
plt.title("Survival by Gender")
plt.show()

# plt.figure(figsize=(6, 4))
# sns.countplot(x="Sex", hue="Survived", data=df['Survived'])
# plt.title("Survival by Gender")
# plt.show()

plt.figure(figsize=(6, 4))
sns.countplot(x="Pclass", hue="Survived", data=df)
plt.title("Survival by Passenger Class")
plt.show()

plt.figure(figsize=(8, 4))
sns.histplot(df["Age"], bins=30, kde=True)
plt.title("Age Distribution")
plt.show()

plt.figure(figsize=(6, 4))
sns.boxplot(x="Survived", y="Age", data=df)
plt.title("Age vs Survival")
plt.show()

plt.figure(figsize=(6, 4))
sns.boxplot(x="Survived", y="Fare", data=df)
plt.title("Fare vs Survival")
plt.show()

plt.figure(figsize=(10, 6))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()


