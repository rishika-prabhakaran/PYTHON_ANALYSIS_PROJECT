import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
home = pd.read_csv(r"C:\Users\USER\Desktop\python basics\PYTHON_ANALYSIS_PROJECT\smart_home_device_usage_data (2).csv")
home.columns = home.columns.str.strip() 
plt.scatter(home['DeviceAgeMonths'], home['EnergyConsumption'], color='salmon')
plt.title('Scatter Plot - Device Age vs Energy Consumption')
plt.xlabel('Device Age (Months)')
plt.ylabel('Energy Consumption')
plt.grid(True)
plt.show()