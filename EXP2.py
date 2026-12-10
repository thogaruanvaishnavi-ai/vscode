import pandas as pd
import matplotlib.pyplot as plt
# Read CSV file into DataFrame
df = pd.read_csv("Motor_Vehicle_Crashes__Case_Information__Three_Year_Window_20251202.csv")
# Count number of crashes per municipality
borough_counts = df['Municipality'].value_counts()
# Plot bar graph
borough_counts.plot(kind='bar', title="Crashes by Municipality")
plt.xlabel("Municipality")
plt.ylabel("Number of Crashes")
plt.show()
