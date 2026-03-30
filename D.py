import pandas as pd
import matplotlib.pyplot as plt
import os

plt.rcParams["figure.figsize"] = (12, 6)
plt.rcParams["figure.dpi"] = 120

if not os.path.exists("plots"):
    os.makedirs("plots")

# load dataset
df = pd.read_csv("Trips_Full Data.csv", parse_dates=["Date"])

# keep only National rows if the column exists
if "Level" in df.columns:
    df = df[df["Level"] == "National"].copy()

print("Columns in Trips_Full Data.csv:")
print(df.columns.tolist())

# correct distance columns for this dataset
distance_cols = [
    "Trips 1-25 Miles",
    "Trips 25-50 Miles",
    "Trips 50-100 Miles",
    "Trips 100-250 Miles",
    "Trips 250-500 Miles",
    "Trips 500+ Miles"
]

# average trips by distance
distance_avg = df[distance_cols].mean()

print("\nAverage trips by distance:")
print(distance_avg)

# plot
plt.figure()
distance_avg.plot(kind="bar")

plt.title("Travellers by Distance Category")
plt.xlabel("Distance Range")
plt.ylabel("Average Number of Trips")
plt.xticks(rotation=45)
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()

#show and save
plt.savefig("plots/D_distance_distribution.png", bbox_inches="tight")
plt.show()