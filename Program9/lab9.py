import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load the World University Rankings Dataset
df = pd.read_csv("world_university_rankings.csv")

print("First Five Records:")
print(df.head())

# 2. Display Dataset Information
print("\nDataset Shape:", df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

# 3. Check Missing Values
print("\nMissing Values:")

print(
    df[
        [
            "University",
            "Teaching",
            "Research",
            "International_Outlook"
        ]
    ].isnull().sum()
)

# 4. Select Required Columns
university_data = df[
    [
        "University",
        "Teaching",
        "Research",
        "International_Outlook"
    ]
].copy()

# Remove missing values
university_data = university_data.dropna()

print(
    "\nNumber of Universities After Cleaning:",
    len(university_data)
)

# 5. Summary Statistics
print("\n----- SUMMARY STATISTICS -----")

print(
    university_data[
        [
            "Teaching",
            "Research",
            "International_Outlook"
        ]
    ].describe()
)

# 6. Top 10 Universities by Teaching Score
top_10_teaching = university_data.sort_values(
    by="Teaching",
    ascending=False
).head(10)

# 7. Teaching Score Barplot
plt.figure(figsize=(10, 6))

sns.barplot(
    data=top_10_teaching,
    x="Teaching",
    y="University"
)

plt.title("Top 10 Universities by Teaching Score")
plt.xlabel("Teaching Score")
plt.ylabel("University")
plt.tight_layout()
plt.show()

# 8. Top 10 Universities by Research Score
top_10_research = university_data.sort_values(
    by="Research",
    ascending=False
).head(10)

# 9. Research Score Barplot
plt.figure(figsize=(10, 6))

sns.barplot(
    data=top_10_research,
    x="Research",
    y="University"
)

plt.title("Top 10 Universities by Research Score")
plt.xlabel("Research Score")
plt.ylabel("University")
plt.tight_layout()
plt.show()

# 10. Top 10 Universities by International Outlook
top_10_international = university_data.sort_values(
    by="International_Outlook",
    ascending=False
).head(10)

# 11. International Outlook Barplot
plt.figure(figsize=(10, 6))

sns.barplot(
    data=top_10_international,
    x="International_Outlook",
    y="University"
)

plt.title("Top 10 Universities by International Outlook Score")
plt.xlabel("International Outlook Score")
plt.ylabel("University")
plt.tight_layout()
plt.show()

# 12. Combined Boxplot
score_data = university_data[
    [
        "Teaching",
        "Research",
        "International_Outlook"
    ]
]

plt.figure(figsize=(9, 6))

sns.boxplot(
    data=score_data
)

plt.title("Distribution of University Ranking Scores")
plt.xlabel("Ranking Category")
plt.ylabel("Score")

plt.tight_layout()
plt.show()