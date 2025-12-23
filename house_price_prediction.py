import pandas as pd
from sklearn.linear_model import LinearRegression

data = {
    "size": [800, 1000, 1200, 1500],
    "price": [4000000, 5000000, 6000000, 7500000]
}

df = pd.DataFrame(data)

X = df[["size"]]
y = df["price"]

model = LinearRegression()
model.fit(X, y)

size = int(input("Enter house size (sq ft): "))
predicted_price = model.predict([[size]])

print("Predicted House Price: ₹", int(predicted_price[0]))
