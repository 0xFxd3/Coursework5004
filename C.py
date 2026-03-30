import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
import numpy as np

# load datasets
small = pd.read_csv("Trips_by_Distance.csv", parse_dates=["Date"])
big = pd.read_csv("Trips_Full Data.csv", parse_dates=["Date"])

# filter National data
small = small[small["Level"] == "National"].copy()
big = big[big["Level"] == "National"].copy()

# match dates
start_date = small["Date"].min()
end_date = small["Date"].max()

big = big[(big["Date"] >= start_date) & (big["Date"] <= end_date)]


# SELECT VARIABLES

X = small[["Number of Trips 10-25"]].values


y = small["Number of Trips 5-10"].values

#here train our model 
model = LinearRegression()
model.fit(X, y)

# predcition for y 
y_pred = model.predict(X)


r2 = r2_score(y, y_pred)
rmse = np.sqrt(mean_squared_error(y, y_pred))

print("R²:", r2)
print("RMSE:", rmse)

#plot it all
plt.figure()
plt.scatter(X, y, label="Actual Data")
plt.plot(X, y_pred, color="red", label="Regression Line")

plt.title("Linear Regression: Distance vs Travel Frequency")
plt.xlabel("Trips 10-25 Miles")
plt.ylabel("Trips 5-10 Miles")

plt.legend()
plt.grid(alpha=0.4)
plt.tight_layout()
plt.show()