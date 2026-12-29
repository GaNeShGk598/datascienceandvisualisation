
import numpy as np
import pandas as pd

# 1. Load the Employee Salary Dataset
df = pd.read_csv("employee_salary.csv")

# 2. Display basic information
print("Dataset Shape:", df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

# 3. Select salary column
salary = df["salary_in_usd"]

# 4. Calculate central tendency
mean_salary = np.mean(salary)
median_salary = np.median(salary)
mode_salary = salary.mode()

# 5. Calculate dispersion
minimum_salary = salary.min()
maximum_salary = salary.max()

salary_range = maximum_salary - minimum_salary
salary_variance = np.var(salary)
salary_std = np.std(salary)

# 6. Display statistical results
print("\n----- SALARY STATISTICS -----")

print("\nMean Salary:")
print(mean_salary)

print("\nMedian Salary:")
print(median_salary)

print("\nMode Salary:")
print(mode_salary)

print("\nMinimum Salary:")
print(minimum_salary)

print("\nMaximum Salary:")
print(maximum_salary)

print("\nSalary Range:")
print(salary_range)

print("\nSalary Variance:")
print(salary_variance)

print("\nSalary Standard Deviation:")
print(salary_std)

# 7. Descriptive statistics
print("\n----- DESCRIPTIVE STATISTICS -----")
print(salary.describe())

# 8. Salary by experience level
salary_by_experience = df.groupby(
    "experience_level"
)["salary_in_usd"].mean()

print("\n----- AVERAGE SALARY BY EXPERIENCE LEVEL -----")
print(salary_by_experience.head(5))

# 9. Detailed salary statistics by experience
experience_statistics = df.groupby(
    "experience_level"
)["salary_in_usd"].agg(
    ["count", "mean", "median", "min", "max", "std"]
)

print("\n----- SALARY STATISTICS BY EXPERIENCE LEVEL -----")
print(experience_statistics.head(5))

# 10. Salary by country
country_count = df["company_location"].value_counts()

valid_countries = country_count[
    country_count >= 5
].index

country_salary = df[
    df["company_location"].isin(valid_countries)
].groupby(
    "company_location"
)["salary_in_usd"].mean().sort_values(
    ascending=False
)

print("\n----- AVERAGE SALARY BY COUNTRY -----")
print(country_salary.head(5))

# 11. Salary by job category
salary_by_job = df.groupby(
    "job_title"
)["salary_in_usd"].mean().sort_values(
    ascending=False
)

print("\n----- AVERAGE SALARY BY JOB CATEGORY -----")
print(salary_by_job.head(5))

# 12. Highest-paying job category
highest_paying_job = salary_by_job.idxmax()
highest_paying_salary = salary_by_job.max()

print("\nHighest-Paying Job Category:")
print(highest_paying_job)
print("Average Salary:", highest_paying_salary)

# 13. Lowest-paying job category
lowest_paying_job = salary_by_job.idxmin()
lowest_paying_salary = salary_by_job.min()

print("\nLowest-Paying Job Category:")
print(lowest_paying_job)
print("Average Salary:", lowest_paying_salary)
