import pandas as pd
import matplotlib.pyplot as plt
import os

csv_path = "../documentation/alert_data.csv"
save_dir = "../documentation/alert_metrics_graph"
os.makedirs(save_dir, exist_ok=True)

df = pd.read_csv(csv_path)

total_alerts = len(df)

# Per-class alert count
class_counts = df["label"].value_counts()

# Average confidence per class
avg_conf = df.groupby("label")["confidence"].mean()

# Save summary
with open(f"{save_dir}/summary.txt", "w") as f:
    f.write("ALERTED DETECTION METRICS\n")
    f.write(f"Total Alerts: {total_alerts}\n\n")
    f.write("Per-Class Alert Count:\n")
    f.write(class_counts.to_string())
    f.write("\n\nAverage Confidence Per Class:\n")
    f.write(avg_conf.to_string())

# -------- Graph 1: Per-Class Alert Count --------
plt.figure()
class_counts.plot(kind="bar")
plt.title("Per-Class Alert Count")
plt.ylabel("Number of Alerts")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(f"{save_dir}/per_class_alert_count.png")
plt.close()

# -------- Graph 2: Confidence Distribution --------
plt.figure()
df["confidence"].hist(bins=12)
plt.title("Alert Confidence Distribution")
plt.xlabel("Confidence")
plt.ylabel("Frequency")
plt.savefig(f"{save_dir}/confidence_distribution.png")
plt.close()

print("Alert metrics generated successfully.")