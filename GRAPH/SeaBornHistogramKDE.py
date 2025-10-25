import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
home = pd.read_csv(r"C:\Users\USER\Desktop\python basics\PYTHON_ANALYSIS_PROJECT\smart_home_device_usage_data (2).csv")
home.columns = home.columns.str.strip() 
sns.histplot(home['UsageHoursPerDay'], bins=20, kde=True, color='orange')
plt.title('Seaborn Histogram with KDE - Usage Hours Per Day')
plt.show()