import pandas as pd
import matplotlib.pyplot as plt

file_path = "C:\Users\Paramesh\Desktop\Task1\API_SP.POP.TOTL_DS2_en_excel_v2_248757.xls"
df = pd.read_excel(file_path, skiprows=3)

year = "2022"
df_filtered = df[["Country Name", year]].dropna().head(10)  # Taking top 10 for clear visualization

plt.figure(figsize=(12,6))
plt.bar(df_filtered["Country Name"], df_filtered[year])
plt.title("Population by Country (Top 10 Countries)")
plt.xlabel("Country")
plt.ylabel("Population")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
