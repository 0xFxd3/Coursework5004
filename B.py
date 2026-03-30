import pandas as pd
import matplotlib.pyplot as plt
import os

plt.rcParams["figure.figsize"] = (12, 6)
plt.rcParams["figure.dpi"] = 120

if not os.path.exists("plots"):
    os.makedirs("plots")

# load dataset
df = pd.read_csv("Trips_by_Distance.csv", parse_dates=["Date"])

# keep only National rows
df = df[df["Level"] == "National"].copy()

# filter the two conditions
trips_10_25 = df[df["Number of Trips 10-25"] > 10_000_000].copy()
trips_50_100 = df[df["Number of Trips 50-100"] > 10_000_000].copy()

# rows where both are true
both = df[
    (df["Number of Trips 10-25"] > 10_000_000) &
    (df["Number of Trips 50-100"] > 10_000_000)
].copy()

print("\nDates where Number of Trips 10-25 > 10,000,000:")
print(trips_10_25[["Date", "Number of Trips 10-25"]])

print("\nDates where Number of Trips 50-100 > 10,000,000:")
print(trips_50_100[["Date", "Number of Trips 50-100"]])

print("\nDates where both conditions are true:")
print(both[["Date", "Number of Trips 10-25", "Number of Trips 50-100"]])

print("\nCount for 10-25:", len(trips_10_25))
print("Count for 50-100:", len(trips_50_100))
print("Count for both:", len(both))

# scatterplot for 10-25
plt.figure()
plt.scatter(trips_10_25["Date"], trips_10_25["Number of Trips 10-25"], label="10-25 miles")
plt.title("Dates Where Number of Trips 10-25 Exceeded 10,000,000")
plt.xlabel("Date")
plt.ylabel("Number of Trips 10-25")
plt.xticks(rotation=45)
plt.grid(alpha=0.4)
plt.tight_layout()
plt.savefig("plots/B_10_25_over_10m.png", bbox_inches="tight")
plt.show()

# scatterplot for 50-100
plt.figure()
plt.scatter(trips_50_100["Date"], trips_50_100["Number of Trips 50-100"], label="50-100 miles")
plt.title("Dates Where Number of Trips 50-100 Exceeded 10,000,000")
plt.xlabel("Date")
plt.ylabel("Number of Trips 50-100")
plt.xticks(rotation=45)
plt.grid(alpha=0.4)
plt.tight_layout()
plt.savefig("plots/B_50_100_over_10m.png", bbox_inches="tight")
plt.show()

# Combined and show
plt.figure()
plt.scatter(trips_10_25["Date"], trips_10_25["Number of Trips 10-25"], label="10-25 miles")
plt.scatter(trips_50_100["Date"], trips_50_100["Number of Trips 50-100"], label="50-100 miles")
plt.title("Comparison of Trips Above 10,000,000")
plt.xlabel("Date")
plt.ylabel("Number of Trips")
plt.legend()
plt.xticks(rotation=45)
plt.grid(alpha=0.4)
plt.tight_layout()
plt.savefig("plots/B_comparison.png", bbox_inches="tight")
plt.show()