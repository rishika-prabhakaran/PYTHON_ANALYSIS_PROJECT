import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
home = pd.read_csv(r"C:\Users\USER\Desktop\python basics\PYTHON_ANALYSIS_PROJECT\smart_home_device_usage_data (2).csv")
plt.figure(figsize=(8, 6))
sns.heatmap(home.corr(numeric_only=True), annot=True, cmap='coolwarm', linewidths=0.5)
plt.title('Heat Map - Correlation Between Numerical Features')
plt.show()