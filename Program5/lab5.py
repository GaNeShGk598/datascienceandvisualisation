
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec

# 1. Load the Automobile Dataset
df = pd.read_csv("automobile.csv")

# 2. Display basic information
print("Dataset Shape:", df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

# 3. Select required columns
auto_data = df[
    ["horsepower", "engine_size", "fuel_efficiency", "price"]
]

# 4. Display summary statistics
print("\n----- SUMMARY STATISTICS -----")
print(auto_data.describe())

# 5. Create dashboard using GridSpec
fig = plt.figure(figsize=(12, 8))

gs = GridSpec(2, 2, figure=fig)

# Horsepower
ax1 = fig.add_subplot(gs[0, 0])
ax1.hist(
    auto_data["horsepower"],
    bins=10
)
ax1.set_title("Horsepower Distribution")
ax1.set_xlabel("Horsepower")
ax1.set_ylabel("Number of Vehicles")

# Engine Size
ax2 = fig.add_subplot(gs[0, 1])
ax2.hist(
    auto_data["engine_size"],
    bins=10
)
ax2.set_title("Engine Size Distribution")
ax2.set_xlabel("Engine Size")
ax2.set_ylabel("Number of Vehicles")

# Fuel Efficiency
ax3 = fig.add_subplot(gs[1, 0])
ax3.hist(
    auto_data["fuel_efficiency"],
    bins=10
)
ax3.set_title("Fuel Efficiency Distribution")
ax3.set_xlabel("Fuel Efficiency")
ax3.set_ylabel("Number of Vehicles")

# Vehicle Price
ax4 = fig.add_subplot(gs[1, 1])
ax4.hist(
    auto_data["price"],
    bins=10
)
ax4.set_title("Vehicle Price Distribution")
ax4.set_xlabel("Price")
ax4.set_ylabel("Number of Vehicles")

fig.suptitle("Automobile Dataset Dashboard")

plt.tight_layout()
plt.show()

# 6. Horsepower vs Fuel Efficiency
plt.figure(figsize=(8, 5))

plt.scatter(
    auto_data["horsepower"],
    auto_data["fuel_efficiency"]
)

plt.title("Horsepower vs Fuel Efficiency")
plt.xlabel("Horsepower")
plt.ylabel("Fuel Efficiency")

plt.grid(True)
plt.tight_layout()
plt.show()
