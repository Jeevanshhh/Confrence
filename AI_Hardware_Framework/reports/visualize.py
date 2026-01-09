import pandas as pd
import matplotlib.pyplot as plt
import os

csv_path = os.path.join("reports", "deployment_report.csv")
if not os.path.exists(csv_path):
    raise FileNotFoundError(f"Report not found at {csv_path}. Run main.py first.")

df = pd.read_csv(csv_path)

plt.figure(figsize=(8,6))
plt.scatter(df["Size (KB)"], df["Accuracy (%)"], c='tab:blue')
for i, row in df.iterrows():
    plt.annotate(row['Model'] + '\n' + row['Hardware'], (row["Size (KB)"], row["Accuracy (%)"]))

plt.xlabel("Model Size (KB)")
plt.ylabel("Accuracy (%)")
plt.title("Accuracy vs Model Size Trade-off")
plt.grid(True)
plt.tight_layout()
plt.show()
