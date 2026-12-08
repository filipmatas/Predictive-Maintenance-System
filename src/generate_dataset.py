import numpy as np
import pandas as pd

# Keep random results consistent
np.random.seed(42)

number_of_records = 1000

# Simulate machine degradation
degradation = np.random.uniform(0, 1, number_of_records)

temperature = np.random.normal(
    70 + degradation * 40, 5, number_of_records
)

vibration = np.random.normal(
    2 + degradation * 8, 0.8, number_of_records
)

rpm = np.random.normal(1500, 100, number_of_records)
load = np.random.normal(70, 10, number_of_records)
runtime = np.random.uniform(0, 5000, number_of_records)

# Keep sensor values within valid ranges
vibration = np.maximum(vibration, 0)
load = np.clip(load, 0, 100)

data = {
    "temperature": temperature,
    "vibration": vibration,
    "rpm": rpm,
    "load": load,
    "runtime": runtime
}

df = pd.DataFrame(data)

# Create failure labels
df["failure"] = (
    (df["temperature"] > 100) |
    (df["vibration"] > 8)
).astype(int)

print(df.head())
print("\nNumber of records:", len(df))

print("\nFailure distribution:")
print(df["failure"].value_counts())

df.to_csv("data/machine_sensor_data.csv", index=False)

print("\nDataset saved successfully!")