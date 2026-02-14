#
# import pandas as pd
# import matplotlib.pyplot as plt
# from linear_regression2 import LinearRegressionScratch
#
# # 2. Create dataset
# data = {
#     'Hours': [2, 3, 4, 5, 6, 7, 8, 9, 10, 6, 5, 4],
#     'Marks': [40, 45, 50, 55, 65, 70, 78, 85, 90, 68, 60, 52]
# }
#
# df = pd.DataFrame(data)
#
# # 3. Explore data
# # print(df.head())
# # print(df.info())
#
# # 4. Separate features and target
# X = df['Hours'].values
# y = df['Marks'].values
#
#
#
#
# # 6. Create and train model
# model = LinearRegressionScratch()
# model.fit(X,y)
#
#
#
# new_student = [4]
# predicted_marks = model.predict(new_student)
#
# print("Predicted Marks:", predicted_marks[0])
#
# # 10. Visualization (Hours vs Marks)
# plt.scatter(df['Hours'], y, label="Actual Data")
# plt.plot(df['Hours'], model.predict(X), label="Regression Line")
#
# plt.xlabel("Study Hours")
# plt.ylabel("Marks")
# plt.legend()
# plt.show()

import pandas as pd
from linear_regression2 import LinearRegressionScratch

df = pd.read_csv("tested.csv")

df = df[['Pclass', 'Sex', 'Age', 'Fare', 'Survived']]

df['Sex'] = df['Sex'].map({'male': 0, 'female': 1})
df['Age'] = df['Age'].fillna(df['Age'].median())
df['Fare'] = df['Fare'].fillna(df['Fare'].median())

X = df[['Pclass', 'Sex', 'Survived', 'Age']].values
y = df['Fare'].values


X = (X - X.mean(axis=0)) / X.std(axis=0)

model = LinearRegressionScratch(lr=0.001, epochs=5000)
model.fit(X, y)

predictions = model.predict(X[:10])
# binary_predictions = (predictions >= 0.5).astype(int)


print("Predicted values:",predictions )
print("Actual values   :", y[:10])

