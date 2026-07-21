from sklearn.tree import DecisionTreeRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import pandas as pd

# Read the semicolon-separated file
data = pd.read_csv("ogwine.csv")

X = data.drop("quality",axis=1)

y = data["quality"]

X_train,X_test,Y_train,Y_test = train_test_split(X,y,test_size=0.2,random_state=42)

model = DecisionTreeRegressor(random_state=42)

model.fit(X_train,Y_train)

ypred = model.predict(X_test)

accuracy = accuracy_score(ypred,Y_test)

print("Accuracy :",accuracy)

# print(ypred)

# print(Y_test)
