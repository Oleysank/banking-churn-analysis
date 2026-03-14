import pandas as pd
import numpy as np

# Setting a seed so your results match mine
np.random.seed(42)
n = 1000

data = {
    'CustomerID': range(10001, 10001 + n),
    'Age': np.random.randint(18, 90, n),
    'Gender': np.random.choice(['Male', 'Female', 'M', 'F', None], n),
    'Tenure': np.random.randint(0, 10, n),
    'Balance': np.random.normal(50000, 20000, n),
    'NumOfProducts': np.random.randint(1, 5, n),
    'HasCrCard': np.random.choice([0, 1, None], n),
    'IsActiveMember': np.random.choice([0, 1], n),
    'EstimatedSalary': np.random.normal(100000, 50000, n),
    'Exited': np.random.choice([0, 1], n, p=[0.8, 0.2])
}

df = pd.DataFrame(data)

# Introduce "Dirty" Data for your wrangling practice
df.loc[df.sample(50).index, 'Age'] = -5  # Impossible ages
df.loc[df.sample(30).index, 'Balance'] = np.nan # Missing balances
df.loc[df.sample(10).index, 'EstimatedSalary'] = 9999999 # Extreme outliers

df.to_csv("bank_churn_raw.csv", index=False)
print("Success: bank_churn_raw.csv has been created!")