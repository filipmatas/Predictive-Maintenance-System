import pandas as pd

data = {
    "machine_id": ["M001", "M002", "M003", "M004"],
    "temperature": [75, 85, 105, 95],
    "vibration": [3.2, 4.5, 8.5, 6.2],
    "rpm": [1500, 1600, 1800, 1700],
    "load": [65, 75, 95, 85],
    "runtime": [120, 250, 500, 350]
}

df = pd.DataFrame(data)

print(df)

df.to_csv("data/machine_data.csv", index=False)

print("Dataset was saved successfully!")

# Load data from CSV
df = pd.read_csv("data/machine_data.csv")

# Calculate average temperature
average_temperature = df["temperature"].mean()

# Find maximum temperature
maximum_temperature = df["temperature"].max()

print("Average temperature:", average_temperature)
print("Maximum temperature:", maximum_temperature)

# Find machines with high temperature and vibration
high_risk = df[
    (df["temperature"] > 90) &
    (df["vibration"] > 6)
]

print("Machines with high temperature and vibration:")
print(high_risk)

def check_machine_status(row):
    if row["temperature"] >= 100 or row["vibration"] >= 8:
        return "CRITICAL"
    elif row["temperature"] >= 90 or row["vibration"] >= 6:
        return "WARNING"
    else:
        return "NORMAL"

# spustí funkciu pre každý riadok tabuľky
df["status"] = df.apply(check_machine_status, axis=1)

print(df[["machine_id", "temperature", "vibration", "status"]])

# vytvorí nový stĺpec s výsledným stavom
status_summary = df["status"].value_counts()

print(status_summary)

import matplotlib.pyplot as plt

# vytvorí stĺpcový graf
status_summary.plot(kind="bar")

plt.title("Machine Status Overview")
plt.xlabel("Machine Status")
plt.ylabel("Number of Machines")

plt.tight_layout()
plt.show()