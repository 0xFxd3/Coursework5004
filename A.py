import pandas as pd
import matplotlib.pyplot as plt
import os

plt.rcParams["figure.figsize"] = (12, 6)
plt.rcParams["figure.dpi"] = 120

if not os.path.exists("plots"):
    os.makedirs("plots")

df = pd.read_csv("Trips_by_Distance.csv", parse_dates=["Date"])

# Keep only national rows
df = df[df["Level"] == "National"].copy()

print("Columns in dataset:")
print(df.columns.tolist())

print("\nFirst 5 rows:")
print(df.head())

print("\nMissing values:")
print(df.isnull().sum())


#trend over time
plt.figure()
plt.plot(df["Date"], df["Population Staying at Home"], label="Staying at Home")
plt.plot(df["Date"], df["Population Not Staying at Home"], label="Not Staying at Home")
plt.title("Population Staying at Home vs Not Staying at Home")
plt.xlabel("Date")
plt.ylabel("Population")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("plots/A_trend_home_vs_not_home.png", bbox_inches="tight")
plt.show()


#weekly avg
df["Week"] = df["Date"].dt.isocalendar().week

weekly_avg = df.groupby("Week")[[
    "Population Staying at Home",
    "Population Not Staying at Home"
]].mean()

print("\nWeekly averages:")
print(weekly_avg)

plt.figure()
weekly_avg.plot(kind="bar")
plt.title("Weekly Average Population: Staying at Home vs Not Staying at Home")
plt.xlabel("Week Number")
plt.ylabel("Population")
plt.xticks(rotation=0)
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig("plots/A_weekly_average_home_vs_not_home.png", bbox_inches="tight")
plt.show()

#distance diistribution
distance_cols = [
    "Number of Trips 1-3",
    "Number of Trips 3-5",
    "Number of Trips 5-10",
    "Number of Trips 10-25",
    "Number of Trips 25-50",
    "Number of Trips 50-100",
    "Number of Trips 100-250",
    "Number of Trips 250-500",
    "Number of Trips >=500"
]

distance_avg = df[distance_cols].mean()

print("\nAverage trips by distance:")
print(distance_avg)

#build it and show it
plt.figure()
distance_avg.plot(kind="bar")
plt.title("Average Trips by Distance Range")
plt.xlabel("Distance Range")
plt.ylabel("Average Number of Trips")
plt.xticks(rotation=45)
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig("plots/A_average_trips_by_distance.png", bbox_inches="tight")
plt.show()