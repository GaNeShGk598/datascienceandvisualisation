
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load the House Prices Dataset
df = pd.read_csv("house_prices.csv")

print("Dataset Shape:", df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

# 2. Select Required Variables
house_data = df[["Area", "Rooms", "SalePrice"]].copy()

# 3. Display Summary Statistics
print("\n----- SUMMARY STATISTICS -----")
print(house_data.describe())

# 4. Scatter Plot: Area vs Sale Price
plt.figure(figsize=(8, 5))

plt.scatter(
    house_data["Area"],
    house_data["SalePrice"]
)

plt.title("Scatter Plot: Area vs Sale Price")
plt.xlabel("House Area")
plt.ylabel("Sale Price")

plt.grid(True)
plt.tight_layout()
plt.show()

# 5. Scatter Plot: Rooms vs Sale Price
plt.figure(figsize=(8, 5))

plt.scatter(
    house_data["Rooms"],
    house_data["SalePrice"]
)

plt.title("Scatter Plot: Rooms vs Sale Price")
plt.xlabel("Number of Rooms")
plt.ylabel("Sale Price")

plt.grid(True)
plt.tight_layout()
plt.show()

# 6. Bubble Plot
plt.figure(figsize=(10, 6))

plt.scatter(
    house_data["Area"],
    house_data["SalePrice"],
    s=house_data["Rooms"] * 50,
    alpha=0.5
)

plt.title("Bubble Plot: Area, Rooms and Sale Price")
plt.xlabel("House Area")
plt.ylabel("Sale Price")

plt.grid(True)
plt.tight_layout()
plt.show()

# 7. Correlation Matrix
correlation_matrix = house_data.corr()

print("\n----- CORRELATION MATRIX -----")
print(correlation_matrix)

# 8. Correlation Heatmap
plt.figure(figsize=(8, 6))

sns.heatmap(
    correlation_matrix,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Correlation Matrix of House Price Variables")
plt.tight_layout()
plt.show()

# 9. Display Important Correlations
area_price_corr = correlation_matrix.loc[
    "Area", "SalePrice"
]

rooms_price_corr = correlation_matrix.loc[
    "Rooms", "SalePrice"
]

area_rooms_corr = correlation_matrix.loc[
    "Area", "Rooms"
]

print("\n----- IMPORTANT CORRELATIONS -----")

print("Area vs Sale Price:", round(area_price_corr, 2))
print("Rooms vs Sale Price:", round(rooms_price_corr, 2))
print("Area vs Rooms:", round(area_rooms_corr, 2))
