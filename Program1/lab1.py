
import numpy as np
import pandas as pd

# 1. Load the dataset
df = pd.read_csv("student-por.csv", sep=",")

# 2. Display basic information
print("Dataset Shape:", df.shape)

# 3. Select student score columns
scores = df[["G1", "G2", "G3"]]

print("\nFirst Five Records:")
print(scores.head())

# 4. Calculate Mean
mean_scores = np.mean(scores, axis=0)

# 5. Calculate Median
median_scores = np.median(scores, axis=0)

# 6. Calculate Mode
mode_scores = scores.mode()

# 7. Calculate Variance
variance_scores = np.var(scores, axis=0)

# 8. Calculate Standard Deviation
std_scores = np.std(scores, axis=0)

# Display results
print("\n----- STATISTICAL ANALYSIS -----")

print("\nMean:")
print(mean_scores)

print("\nMedian:")
print(median_scores)

print("\nMode:")
print(mode_scores)

print("\nVariance:")
print(variance_scores)

print("\nStandard Deviation:")
print(std_scores)

# 9. Descriptive statistics
print("\n----- DESCRIPTIVE STATISTICS -----")
print(scores.describe())

# 10. Compare average scores
average_scores = scores.mean()

print("\n----- AVERAGE SCORE BY ASSESSMENT -----")
print(average_scores)

# 11. Highest and lowest average
print("\nHighest Average Score:", average_scores.idxmax())
print("Lowest Average Score:", average_scores.idxmin())

# 12. Identify performance trend
print("\n----- PERFORMANCE TREND -----")

if average_scores["G3"] > average_scores["G1"]:
    print("Student performance improved from G1 to G3.")
elif average_scores["G3"] < average_scores["G1"]:
    print("Student performance decreased from G1 to G3.")
else:
    print("Student performance remained approximately the same.")
