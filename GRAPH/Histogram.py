import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
home = pd.read_csv(r"C:\Users\USER\Desktop\python basics\PYTHON_ANALYSIS_PROJECT\smart_home_device_usage_data (2).csv")
home.columns = home.columns.str.strip() 
plt.hist(home['UsageHoursPerDay'], bins=20, color='lightgreen', edgecolor='black')
plt.title('Histogram - Usage Hours Per Day')
plt.xlabel('Usage Hours Per Day')
plt.ylabel('Frequency')
plt.grid(True)
plt.show()