# Using ANOVA to calculate F-statistic and p-value for data analysis

from pathlib import Path

import pandas as pd
from scipy.stats import f_oneway

file_path = Path(__file__).resolve().parents[1] / "data" / "fares.csv"
data = pd.read_csv(file_path, delimiter=';')

# ANOVA for 'Price' based on 'Chosen Variable'
grouped_data = [group['Price'].values for _, group in data.groupby('Class Type')]

# Perform one-way ANOVA
f_stat, p_value = f_oneway(*grouped_data)

print("F-statistic:", f_stat)
print("P-value:", p_value)

# Analysing Variances for different sets of groups for each variable
group_variances = data.groupby('Chosen Variable')['Price'].var()
print(group_variances)

# Result:
if p_value < 0.05:
    print("Significant differences in mean Price across groups.")
else:
    print("No significant differences in mean Price across groups.")
