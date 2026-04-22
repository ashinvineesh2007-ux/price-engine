import pandas as pd
from sklearn.linear_model import LogisticRegression
import pickle

data = pd.read_csv("data/users.csv")

X = data[['visits','cart_value','time_on_page','device','user_type','discount']]
y = data['purchased']
model = LogisticRegression()
model.fit(X,y)

with open("pricing_model.pkl","wb") as f:
    pickle.dump(model,f)

print("Model trained successfully")