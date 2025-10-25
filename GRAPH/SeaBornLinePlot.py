import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
home = pd.read_csv(r"C:\Users\USER\Desktop\python basics\PYTHON_ANALYSIS_PROJECT\smart_home_device_usage_data (2).csv")
home.columns = home.columns.str.strip() 
sns.lineplot(x='DeviceAgeMonths', y='SmartHomeEfficiency', data=home, color='purple', marker='o')
plt.title('Seaborn Line Plot - Efficiency by Device Age')
plt.show()