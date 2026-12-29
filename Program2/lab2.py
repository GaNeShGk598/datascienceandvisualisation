
import pandas as pd

# 1. Load the Titanic Dataset
df = pd.read_csv("titanic.csv")

# 2. Display basic information
print("Dataset Shape:", df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nDataset Information:")
df.info()

# 3. Check missing values
print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

# 4. Handle missing Age values
median_age = df["Age"].median()
df["Age"] = df["Age"].fillna(median_age)

# 5. Check missing values after cleaning
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# 6. Summary statistics
print("\n----- SUMMARY STATISTICS -----")
print(df.describe())

# 7. Filter passengers above 30 years
passengers_above_30 = df[df["Age"] > 30]

print("\n----- PASSENGERS ABOVE 30 YEARS -----")
print("Number of passengers:", len(passengers_above_30))
print(
    passengers_above_30[
        ["PassengerId", "Sex", "Age", "Pclass", "Survived"]
    ].head(5)
)

# 8. Filter female passengers
female_passengers = df[df["Sex"] == "female"]

print("\n----- FEMALE PASSENGERS -----")
print("Number of female passengers:", len(female_passengers))
print(
    female_passengers[
        ["PassengerId", "Sex", "Age", "Pclass", "Survived"]
    ].head(5)
)

# 9. Filter first-class passengers
first_class_passengers = df[df["Pclass"] == 1]

print("\n----- FIRST-CLASS PASSENGERS -----")
print("Number of first-class passengers:", len(first_class_passengers))
print(
    first_class_passengers[
        ["PassengerId", "Sex", "Age", "Pclass", "Survived"]
    ].head(5)
)

# 10. Filter female passengers above 30
female_above_30 = df[
    (df["Sex"] == "female") &
    (df["Age"] > 30)
]

print("\n----- FEMALE PASSENGERS ABOVE 30 -----")
print("Number of passengers:", len(female_above_30))
print(
    female_above_30[
        ["PassengerId", "Sex", "Age", "Pclass", "Survived"]
    ].head(5)
)

# 11. Overall survival rate
survival_rate = df["Survived"].mean()

print("\n----- OVERALL SURVIVAL RATE -----")
print("Survival Rate:", survival_rate)
print("Survival Rate (%):", survival_rate * 100)

# 12. Survival rate by gender and passenger class
survival_gender_class = df.groupby(
    ["Sex", "Pclass"]
)["Survived"].mean()

print("\n----- SURVIVAL RATE BY GENDER AND CLASS -----")
print(survival_gender_class)

print("\nPercentage:")
print(survival_gender_class * 100)
