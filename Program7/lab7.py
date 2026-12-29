import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load the Heart Disease Dataset
df = pd.read_csv("heart_disease.csv")

# 2. Display Dataset Information
print("\nDataset Shape:", df.shape)
print("\nColumn Names:")
print(df.columns.tolist())

# 3. Select Required Columns
heart_data = df[["age", "chol", "target"]].copy()

# 4. Age Distribution Analysis
print("\n----- AGE DISTRIBUTION -----")

print("Minimum Age:", heart_data["age"].min())
print("Maximum Age:", heart_data["age"].max())
print("Mean Age:", round(heart_data["age"].mean(), 2))
print("Median Age:", heart_data["age"].median())

# 5. Age Comparison by Disease Status
print("\n----- AGE BY DISEASE STATUS -----")

age_by_disease = heart_data.groupby("target")["age"].agg(["mean", "median"])
print(age_by_disease)

# 6. Cholesterol Analysis
print("\n----- CHOLESTEROL ANALYSIS -----")

print("Minimum Cholesterol:", heart_data["chol"].min())
print("Maximum Cholesterol:", heart_data["chol"].max())
print("Mean Cholesterol:", round(heart_data["chol"].mean(), 2))
print("Median Cholesterol:", heart_data["chol"].median())

# 7. Cholesterol Comparison by Disease Status
print("\n----- CHOLESTEROL BY DISEASE STATUS -----")

chol_by_disease = heart_data.groupby("target")["chol"].agg(["mean", "median"])
print(chol_by_disease)

# 8. Boxplot - Age by Disease Status
plt.figure(figsize=(8, 5))

sns.boxplot(
    x="target",
    y="age",
    data=heart_data
)

plt.title("Age Distribution by Heart Disease Status")
plt.xlabel("Heart Disease Status")
plt.ylabel("Age")

plt.tight_layout()
plt.show()

# 9. Boxplot - Cholesterol by Disease Status
plt.figure(figsize=(8, 5))

sns.boxplot(
    x="target",
    y="chol",
    data=heart_data
)

plt.title("Cholesterol Levels by Disease Status")
plt.xlabel("Heart Disease Status")
plt.ylabel("Cholesterol")

plt.tight_layout()
plt.show()

# 10. Violin Plot - Age by Disease Status
plt.figure(figsize=(8, 5))

sns.violinplot(
    x="target",
    y="age",
    data=heart_data
)

plt.title("Age Distribution by Heart Disease Status")
plt.xlabel("Heart Disease Status")
plt.ylabel("Age")

plt.tight_layout()
plt.show()

# 11. Violin Plot - Cholesterol by Disease Status
plt.figure(figsize=(8, 5))

sns.violinplot(
    x="target",
    y="chol",
    data=heart_data
)

plt.title("Cholesterol Distribution by Heart Disease Status")
plt.xlabel("Heart Disease Status")
plt.ylabel("Cholesterol")

plt.tight_layout()
plt.show()