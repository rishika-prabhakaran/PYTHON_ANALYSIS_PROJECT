import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
home = pd.read_csv(r"C:\Users\USER\Desktop\python basics\PYTHON_ANALYSIS_PROJECT\smart_home_device_usage_data (2).csv")

home.columns = home.columns.str.strip() 
device_counts = home['DeviceType'].value_counts()
plt.pie(device_counts.values, labels=device_counts.index, autopct='%1.1f%%', startangle=140)
plt.title('Pie Chart - Device Type Share')
plt.show()