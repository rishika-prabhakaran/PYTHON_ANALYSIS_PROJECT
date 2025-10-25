import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
home = pd.read_csv(r"C:\Users\USER\Desktop\python basics\PYTHON_ANALYSIS_PROJECT\smart_home_device_usage_data (2).csv")
sns.boxplot(x='DeviceType', y='EnergyConsumption', data=home)
plt.title('Box Plot - Energy Consumption Distribution by Device Type')
plt.xticks(rotation=45)
plt.show()