import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

df = pd.read_csv('spam_ham_dataset.csv', encoding='latin-1')
df = df[['text','label_num']]
df.columns = ["message",'label']
# print(df.head())

X = df['message']
y = df['label']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

vectorizer = TfidfVectorizer(stop_words='english')
X_train = vectorizer.fit_transform(X_train)
X_test = vectorizer.transform(X_test)

# print(X_train, y_train)

model = LogisticRegression()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
print(accuracy_score(y_test, y_pred))
cm = confusion_matrix(y_test,y_pred)
print(f" confusion matrix{cm}")
print(classification_report(y_test, y_pred))

plt.figure(figsize=(6,4))
sns.heatmap(cm, annot=True, fmt='d')
plt.xlabel("predicted")
plt.ylabel("actual")
plt.title("confusion matrix")

plt.show()

sns.countplot(x=df['label'])
plt.title("spam vs Not spam")
plt.show()


# text = input("enter the message/email to check whether it is spam or not")
# text_vector = vectorizer.transform([text])
# answer = model.predict(text_vector)
# print(answer)