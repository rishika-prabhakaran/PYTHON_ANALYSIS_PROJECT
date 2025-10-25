import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
home = pd.read_csv(r"C:\Users\USER\Desktop\python basics\PYTHON_ANALYSIS_PROJECT\smart_home_device_usage_data (2).csv")
home.columns = home.columns.str.strip()   
print(home.head())  
print(home.columns) 
x = home['DeviceType'].value_counts().index
y = home['DeviceType'].value_counts().values
plt.bar(x, y, color='skyblue')
plt.title('Bar Chart - Device Type Distribution')
plt.xlabel('Device Type')
plt.ylabel('Count')
plt.show()