
import pandas as pd
import matplotlib.pyplot as plt

# 1. Load the NIFTY 50 Historical Stock Prices Dataset
df = pd.read_csv("NIFTY50_Historical.csv")

# 2. Display basic information
print("Dataset Shape:", df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

# 3. Convert Date to datetime
df["Date"] = pd.to_datetime(df["Date"])

# 4. Sort data by date
df = df.sort_values("Date")

# 5. Find highest and lowest closing prices
highest_close = df["Close"].max()
lowest_close = df["Close"].min()

highest_row = df.loc[df["Close"].idxmax()]
lowest_row = df.loc[df["Close"].idxmin()]

print("\n----- CLOSING PRICE ANALYSIS -----")

print("Highest Closing Price:")
print("Date:", highest_row["Date"])
print("Value:", highest_close)

print("\nLowest Closing Price:")
print("Date:", lowest_row["Date"])
print("Value:", lowest_close)

# 6. Plot closing prices
plt.figure(figsize=(12, 6))

plt.plot(
    df["Date"],
    df["Close"],
    label="NIFTY 50 Closing Price"
)

plt.scatter(
    highest_row["Date"],
    highest_row["Close"],
    label="Highest Closing Price"
)

plt.scatter(
    lowest_row["Date"],
    lowest_row["Close"],
    label="Lowest Closing Price"
)

plt.title("NIFTY 50 Historical Closing Prices")
plt.xlabel("Date")
plt.ylabel("Closing Price")

plt.legend()
plt.grid(True)

plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

# 7. Create Year column
df["Year"] = df["Date"].dt.year

# 8. Calculate yearly average closing price
yearly_average = df.groupby("Year")["Close"].mean()

print("\n----- YEARLY AVERAGE CLOSING PRICE -----")
print(yearly_average)

# 9. Plot yearly average
plt.figure(figsize=(10, 5))

plt.plot(
    yearly_average.index,
    yearly_average.values,
    marker="o"
)

plt.title("Average NIFTY 50 Closing Price by Year")
plt.xlabel("Year")
plt.ylabel("Average Closing Price")

plt.grid(True)

plt.tight_layout()
plt.show()
