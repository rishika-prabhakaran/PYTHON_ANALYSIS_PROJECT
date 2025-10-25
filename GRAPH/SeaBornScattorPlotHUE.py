import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
home = pd.read_csv(r"C:\Users\USER\Desktop\python basics\PYTHON_ANALYSIS_PROJECT\smart_home_device_usage_data (2).csv")
home.columns = home.columns.str.strip()   
print(home.head())  
print(home.columns) 
sns.scatterplot(x='DeviceAgeMonths', y='EnergyConsumption', hue='DeviceType', data=home)
plt.title('Seaborn Scatter Plot - Energy Consumption by Device Type')
plt.show()