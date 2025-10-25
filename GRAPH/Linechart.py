import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
home = pd.read_csv(r"C:\Users\USER\Desktop\python basics\PYTHON_ANALYSIS_PROJECT\smart_home_device_usage_data (2).csv")
home.columns = home.columns.str.strip()   
print(home.head())  
print(home.columns) 

x = home['DeviceAgeMonths']
y = home['SmartHomeEfficiency']
plt.plot(x, y, color='blue', marker='o')
plt.title('Line Chart - Smart Home Efficiency over Device Age')
plt.xlabel('Device Age (Months)')
plt.ylabel('Smart Home Efficiency')
plt.grid(True)
plt.show()
