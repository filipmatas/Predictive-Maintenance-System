import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/machine_sensor_data.csv")

# Display the number of rows and columns in the dataset
print("Dataset shape:")
print(df.shape)

# Display information about columns, data types and missing values
print("\nDataset information:")
df.info()

# Display descriptive statistics for numerical columns
print("\nStatistical summary:")
print(df.describe())

# Count records with negative vibration values
negative_vibration = (df["vibration"] < 0).sum()

# Count records with load values above 100 percent
excessive_load = (df["load"] > 100).sum()

# Display the number of invalid records
print("\nData quality check:")
print("Negative vibration values:", negative_vibration)
print("Load values above 100%:", excessive_load)

# Fix negative vibration values
df["vibration"] = df["vibration"].clip(lower=0)

# Keep load values between 0 and 100
df["load"] = df["load"].clip(0, 100)

# Check the minimum and maximum values
print("Minimum vibration:", df["vibration"].min())
print("Minimum load:", df["load"].min())
print("Maximum load:", df["load"].max())

# Check data after correction
print("\nData quality check after correction:")
print("Negative vibration values:", (df["vibration"] < 0).sum())
print("Load values above 100%:", (df["load"] > 100).sum())

# Create a histogram of machine temperatures
plt.hist(df["temperature"], bins=20)

plt.title("Machine Temperature Distribution")
plt.xlabel("Temperature (°C)")
plt.ylabel("Number of measurements")

plt.show()

# Create a scatter plot of temperature and vibration
plt.scatter(df["temperature"], df["vibration"])

plt.title("Temperature vs Vibration")
plt.xlabel("Temperature (°C)")
plt.ylabel("Vibration")

plt.show()

# Calculate correlation between temperature and vibration
correlation = df["temperature"].corr(df["vibration"])

# Display the correlation value
print("Temperature-Vibration correlation:", correlation)

# Calculate correlations between all numeric columns
correlation_matrix = df.corr()

# Display the correlation matrix
print("\nCorrelation matrix:")
print(correlation_matrix)

# Create a simple correlation heatmap
plt.figure(figsize=(8, 6))
plt.imshow(correlation_matrix, cmap="coolwarm")
plt.colorbar()
plt.title("Sensor Correlation Matrix")
plt.show()

# Compare sensor values for machines with and without failure
failure_summary = df.groupby("failure")[
    ["temperature", "vibration", "rpm", "load", "runtime"]
].mean()

print("\nAverage sensor values by failure status:")
print(failure_summary)

# Compare average temperature and vibration
failure_summary[["temperature", "vibration"]].plot(kind="bar")

plt.title("Sensor Values by Failure Status")
plt.xlabel("Failure (0 = No Failure, 1 = Failure)")
plt.ylabel("Average Value")
plt.xticks(rotation=0)
plt.legend()
plt.tight_layout()
plt.show()