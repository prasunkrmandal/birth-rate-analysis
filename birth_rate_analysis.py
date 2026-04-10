import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load Data
print("Loading data...")
births = pd.read_csv("births.csv")

# 2. Basic Data Cleaning
births['day'].fillna(0, inplace=True)
births['day'] = births['day'].astype(int)

# Create a 'decade' column
births['decade'] = 10 * (births['year'] // 10)

# 3. Visualize Total Births per Year by Decade
sns.set_theme() # Updated from sns.set()
birth_decade = births.pivot_table('births', index='decade', columns='gender', aggfunc='sum')
birth_decade.plot()
plt.ylabel("Total births per year")
plt.title("Total Births per Year by Decade and Gender")
plt.show()

# 4. Remove Outliers via Robust Sigma-Clipping
print("Removing outliers...")
quartiles = np.percentile(births['births'], [25, 50, 75])
mu = quartiles[1]
sig = 0.74 * (quartiles[2] - quartiles[0])

# Filter out rows with births outside these values
births = births.query('(births > @mu - 5 * @sig) & (births < @mu + 5 * @sig)')

# 5. Format Dates
births['day'] = births['day'].astype(int)
births.index = pd.to_datetime(10000 * births.year + 
                              100 * births.month + 
                              births.day, format='%Y%m%d')
births['dayofweek'] = births.index.dayofweek

# 6. Visualize Mean Births by Day of Week
births.pivot_table('births', index='dayofweek', columns='decade', aggfunc='mean').plot()
plt.gca().set_xticks(range(7))
plt.gca().set_xticklabels(['Mon', 'Tues', 'Wed', 'Thurs', 'Fri', 'Sat', 'Sun'])
plt.ylabel('Mean births by day')
plt.title('Mean Births by Day of the Week')
plt.show()

# 7. Visualize Average Births by Date of the Year
births_month = births.pivot_table('births', [births.index.month, births.index.day])

# Using pd.Timestamp instead of the deprecated pd.datetime
births_month.index = [pd.Timestamp(2012, month, day) for (month, day) in births_month.index]

fig, ax = plt.subplots(figsize=(12, 4))
births_month.plot(ax=ax)
plt.title('Average Births by Date of the Year')
plt.ylabel('Average Births')
plt.xlabel('Date')
plt.show()