# Banking Churn Analysis: Statistical Forensics 
 
## 1. Executive Summary 
This project analyzes customer attrition for a banking institution using a dataset of 1,000 clients. The primary objective was to determine if financial indicators, specifically account balances, are significant drivers of churn. 
 
## 2. Data Wrangling & Quality Control 
* **Inconsistency Correction:** Standardized gender labels and handled missing data using median imputation. 
* **Outlier Management:** Identified extreme salary outliers (KES 9.9M+) that skewed the mean by nearly 100%. Post-cleaning, the Standard Deviation dropped from KES 986,850 to KES 48,968, ensuring a normal distribution for analysis. 
 
## 3. Statistical Analysis 
* **Inferential Testing:** Conducted an Independent Samples T-test on account balances between 'Stayed' and 'Exited' groups. 
* **Result:** A P-value of 0.3167 was observed. Since p > 0.05, we failed to reject the null hypothesis, concluding that account balance is not a statistically significant driver of churn in this sample. 
* **Visual Evidence:** Correlation Heatmaps and Boxplots confirmed that variables are largely independent, with no single financial feature acting as a dominant predictor. 
