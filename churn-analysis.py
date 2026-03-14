import pandas as pd
import numpy as np

# LOAD DATA
df = pd.read_csv("bank_churn_raw.csv")

# BEFORE CLEANING:
print("--- STATS BEFORE CLEANING ---")
print(f"Mean Salary:   KES {df['EstimatedSalary'].mean():,.0f}")
print(f"Median Salary: KES {df['EstimatedSalary'].median():,.0f}")
print(f"Standard Dev:  KES {df['EstimatedSalary'].std():,.0f}")

# WRANGLING (Cleaning the noise)
# Standardize Gender (Wrangling inconsistent strings like 'M' or 'F')
df['Gender'] = df['Gender'].replace({'M': 'Male', 'F': 'Female'}).fillna(df['Gender'].mode()[0])

# Fix impossible Ages (Economic Logic: Negative age is a data entry error)
df.loc[df['Age'] < 0, 'Age'] = df['Age'].median()

# Handle Salary Outliers (Removing the 9,999,999 entries)
# We use the median for outliers to keep the distribution honest
df.loc[df['EstimatedSalary'] > 1000000, 'EstimatedSalary'] = df['EstimatedSalary'].median()

# AFTER CLEANING: The "Truth"
print("\n--- STATS AFTER CLEANING ---")
print(f"Mean Salary:   KES {df['EstimatedSalary'].mean():,.0f}")
print(f"Median Salary: KES {df['EstimatedSalary'].median():,.0f}")
print(f"Standard Dev:  KES {df['EstimatedSalary'].std():,.0f}")

# Save the clean version for our next phase (Inferential Stats)
df.to_csv("bank_churn_cleaned.csv", index=False)

from scipy import stats

# GROUPING THE DATA
stayed = df[df['Exited'] == 0]['Balance'].dropna()
left = df[df['Exited'] == 1]['Balance'].dropna()

# 2PERFORM A T-TEST
# We compare the means of the two groups
t_stat, p_val = stats.ttest_ind(stayed, left)

print("\n--- INFERENTIAL STATISTICS (FIXED) ---")
print(f"Sample Size (Stayed): {len(stayed)}")
print(f"Sample Size (Left):   {len(left)}")
print(f"P-Value: {p_val:.4f}")

# 3. INTERPRET THE INTEGRITY
if p_val < 0.05:
    print("RESULT: Statistically Significant. The balance impacts churn.")
else:
    print("RESULT: Not Significant. Churn is likely driven by other factors.")

import matplotlib.pyplot as plt
import seaborn as sns

# Set the visual style
sns.set_theme(style="whitegrid")

# Create the plot
plt.figure(figsize=(10, 6))
sns.boxplot(x='Exited', y='Balance', data=df)

# Add titles and labels for the "Story"
plt.title('Comparison of Bank Balances: Stayed (0) vs. Left (1)', fontsize=15)
plt.xlabel('Customer Status (0 = Stayed, 1 = Exited)', fontsize=12)
plt.ylabel('Balance (KES)', fontsize=12)

# Save the plot
plt.savefig('balance_dist_plot.png')
print("\nSuccess: 'balance_dist_plot.png' has been saved. Open it to see the overlap!")
plt.show()

# SELECT NUMERIC COLUMNS ONLY
# drop CustomerID because it's just a label and shouldn't be part of math
numeric_df = df.drop(columns=['CustomerID']).select_dtypes(include=[np.number])

# CALCULATE CORRELATIONS
corr_matrix = numeric_df.corr()

# VISUALIZE WITH A HEATMAP
plt.figure(figsize=(12, 8))
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=".2f")
plt.title('Variable Correlation Heatmap', fontsize=15)

# Save and show
plt.savefig('correlation_heatmap.png')
print("\nSuccess: 'correlation_heatmap.png' saved. Look at the 'Exited' row!")
plt.show()