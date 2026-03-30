import pandas as pd
import dask.dataframe as dd
import matplotlib.pyplot as plt
import time
import os

plt.rcParams["figure.figsize"] = (10, 5)
plt.rcParams["figure.dpi"] = 120

if not os.path.exists("plots"):
    os.makedirs("plots")

#process function serial
def serial_processing():
    start = time.time()

    df = pd.read_csv("Trips_by_Distance.csv", parse_dates=["Date"])
    df = df[df["Level"] == "National"].copy()

    weekly_avg = df.groupby(df["Date"].dt.isocalendar().week)[
        ["Population Staying at Home", "Population Not Staying at Home"]
    ].mean()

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

    elapsed = time.time() - start
    return elapsed, weekly_avg, distance_avg


#parrarel process
def parallel_processing(npartitions):
    start = time.time()

    ddf = dd.read_csv(
        "Trips_by_Distance.csv",
        assume_missing=True,
        dtype={
            "County Name": "object",
            "State Postal Code": "object"
        }
    )

    ddf["Date"] = dd.to_datetime(ddf["Date"])
    ddf = ddf[ddf["Level"] == "National"]

    # repartition first
    ddf = ddf.repartition(npartitions=npartitions)

    ddf["Week"] = ddf["Date"].dt.isocalendar().week

    weekly_avg = ddf.groupby("Week")[
        ["Population Staying at Home", "Population Not Staying at Home"]
    ].mean().compute()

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

    distance_avg = ddf[distance_cols].mean().compute()

    elapsed = time.time() - start
    return elapsed, weekly_avg, distance_avg


#test
serial_time, serial_weekly, serial_distance = serial_processing()
parallel_10_time, parallel_10_weekly, parallel_10_distance = parallel_processing(10)
parallel_20_time, parallel_20_weekly, parallel_20_distance = parallel_processing(20)

print("Serial processing time:", serial_time)
print("Parallel processing time (10 partitions):", parallel_10_time)
print("Parallel processing time (20 partitions):", parallel_20_time)

#save our table
results = pd.DataFrame({
    "Method": ["Serial", "Parallel (10)", "Parallel (20)"],
    "Time (seconds)": [serial_time, parallel_10_time, parallel_20_time]
})

print("\nTiming Results:")
print(results)

results.to_csv("plots/parallel_timing_results.csv", index=False)

#plot and show
plt.figure()
plt.bar(results["Method"], results["Time (seconds)"])
plt.title("Serial vs Parallel Processing Time")
plt.xlabel("Processing Method")
plt.ylabel("Time (seconds)")
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig("plots/E_parallel_timing_comparison.png", bbox_inches="tight")
plt.show()