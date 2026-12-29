import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load the Flight Delays Dataset
df = pd.read_csv("flight_delays.csv")

print("Dataset Shape:", df.shape)
print("\nColumn Names:")
print(df.columns.tolist())

# 2. Select Required Variables
flight_data = df[
    ["DepDelay", "ArrDelay", "Distance", "AirTime"]
].copy()

# 3. Check Missing Values
print("\nMissing Values:")
print(flight_data.isnull().sum())

# 4. Remove Missing Values
flight_data = flight_data.dropna()

print(
    "\nNumber of Records After Cleaning:",
    len(flight_data)
)

# 5. Summary Statistics
print("\n----- SUMMARY STATISTICS -----")
print(flight_data.describe())

# 6. Correlation Matrix
correlation_matrix = flight_data.corr()

print("\n----- CORRELATION MATRIX -----")
print(correlation_matrix)

# 7. Heatmap
plt.figure(figsize=(8, 6))

sns.heatmap(
    correlation_matrix,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Correlation Heatmap of Flight Delay Variables")
plt.tight_layout()
plt.show()

# 8. Departure and Arrival Delay Correlation
delay_correlation = correlation_matrix.loc[
    "DepDelay",
    "ArrDelay"
]

print(
    "\nCorrelation between Departure Delay and "
    "Arrival Delay:",
    round(delay_correlation, 2)
)

# 9. Pairplot
sns.pairplot(
    flight_data[
        ["DepDelay", "ArrDelay", "Distance", "AirTime"]
    ]
)

plt.suptitle(
    "Pairplot of Flight Delay Variables",
    y=1.02
)

plt.show()

# 10. Compare Departure and Arrival Delays
plt.figure(figsize=(9, 5))

sns.kdeplot(
    data=flight_data,
    x="DepDelay",
    label="Departure Delay"
)

sns.kdeplot(
    data=flight_data,
    x="ArrDelay",
    label="Arrival Delay"
)

plt.title("KDE Plot of Departure and Arrival Delays")
plt.xlabel("Delay in Minutes")
plt.ylabel("Density")

plt.legend()
plt.tight_layout()
plt.show()