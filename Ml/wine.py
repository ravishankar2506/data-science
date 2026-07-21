from sklearn.tree import DecisionTreeRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import pandas as pd

import pandas as pd

data = pd.read_csv("water.csv")

X = data.drop("Potability",axis=1)

y = data["Potability"]

X_train,X_test,Y_train,Y_test = train_test_split(X,y,test_size=0.2,random_state=42)

model = DecisionTreeRegressor(random_state=42)

model.fit(X_train,Y_train)

ypred = model.predict(X_test)

accuracy = accuracy_score(ypred,Y_test)

print("Accuracy :",accuracy)

# print(ypred)

# print(Y_test)

# print(data.head())