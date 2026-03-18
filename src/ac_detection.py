import pandas as pd
import matplotlib.pyplot as plt

# ==================================
# LOAD DATA
# ==================================

df = pd.read_excel("data/for_assign.xlsx")

# convert timestamp (ms → datetime)
df["device_timestamp"] = pd.to_datetime(df["device_timestamp"], unit="ms")

df = df.sort_values("device_timestamp")

# create elapsed time
df["time_sec"] = (
    df["device_timestamp"] - df["device_timestamp"].iloc[0]
).dt.total_seconds()

# ==================================
# BASIC DATA INFORMATION
# ==================================

print("\n===== DATA SUMMARY =====")

print("Total readings:", len(df))
print("Minimum current:", df["current"].min())
print("Median current:", df["current"].median())
print("Average current:", df["current"].mean())
print("Maximum current:", df["current"].max())

# ==================================
# BASELINE ELECTRICITY
# ==================================

baseline = df["current"].median()

print("\nBaseline electricity (normal devices):", round(baseline,2), "A")

# ==================================
# CLASSIFY LOAD TYPES
# ==================================

df["load_type"] = "Normal"

df.loc[df["current"] > baseline + 2, "load_type"] = "Medium Load"
df.loc[df["current"] > baseline + 6, "load_type"] = "Heavy Load"

# ==================================
# DETECT HEAVY LOAD EVENTS
# ==================================

df["heavy_flag"] = df["current"] > baseline + 6

df["group"] = (df["heavy_flag"] != df["heavy_flag"].shift()).cumsum()

events = df[df["heavy_flag"]].groupby("group").agg(
    start=("time_sec","min"),
    end=("time_sec","max"),
    avg_current=("current","mean")
)

events["duration_sec"] = events["end"] - events["start"]

# AC-like events → long heavy usage
ac_events = events[events["duration_sec"] > 600]

print("\n===== POSSIBLE AC EVENTS =====")
print(ac_events)

# ==================================
# PLOT GRAPH
# ==================================

plt.figure(figsize=(14,6))

# normal load
normal = df[df["load_type"] == "Normal"]
plt.scatter(normal["time_sec"], normal["current"],
            color="green", s=5, label="Normal Load")

# medium load
medium = df[df["load_type"] == "Medium Load"]
plt.scatter(medium["time_sec"], medium["current"],
            color="orange", s=8, label="Medium Appliance")

# heavy load
heavy = df[df["load_type"] == "Heavy Load"]
plt.scatter(heavy["time_sec"], heavy["current"],
            color="red", s=10, label="Heavy Appliance")

# highlight AC-like periods
for _, row in ac_events.iterrows():
    plt.axvspan(row["start"], row["end"], color="red", alpha=0.2)

plt.axhline(baseline, linestyle="--", color="blue",
            label="Baseline electricity")

plt.xlabel("Time (seconds since start)")
plt.ylabel("Current (Ampere)")
plt.title("Electrical Usage Pattern Analysis")

plt.legend()
plt.grid(True)

plt.show()