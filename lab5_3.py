import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

np.random.seed(42)
order_ids = np.arange(1, 101)
normal_deliveries = np.random.normal(loc=32.0, scale=6.5, size=97).round(1)
outlier_deliveries = np.array([68.0, 71.0, 75.0])
delivery_times = np.concatenate([normal_deliveries, outlier_deliveries])

pd.DataFrame({
    "OrderID": order_ids,
    "DeliveryTime(min)": delivery_times
}).to_csv("delivery_times.csv", index=False)

df = pd.read_csv("delivery_times.csv")
real_times = df["DeliveryTime(min)"]

mean_val = real_times.mean()
std_val = real_times.std()
print(f"Real delivery times -- Mean: {mean_val:.1f} min Std: {std_val:.1f} min")

sim_times = np.random.normal(loc=mean_val, scale=std_val, size=100)
print(f"Simulated 100 values from Normal(mean={mean_val:.1f}, std={std_val:.1f})")

plt.figure(figsize=(8, 4))
plt.hist(real_times, bins=15, alpha=0.65, label="Real Delivery Times", color="steelblue")
plt.hist(sim_times, bins=15, alpha=0.65, label="Simulated Delivery Times", color="coral")
plt.xlabel("DeliveryTime(min)")
plt.ylabel("Frequency")
plt.title("Real vs. Simulated Delivery Times")
plt.legend()
plt.tight_layout()
plt.savefig("delivery_comparison_histogram.png")

print("Missing values:", real_times.isnull().sum())

plt.figure(figsize=(6, 4))
plt.boxplot(real_times)
plt.ylabel("DeliveryTime(min)")
plt.title("Delivery Time Boxplot")
plt.tight_layout()
plt.savefig("delivery_boxplot.png")

q25, q50, q75 = np.percentile(real_times, [25, 50, 75])
print(f"Percentiles -- 25th: {q25:.1f} 50th: {q50:.1f} 75th: {q75:.1f}")

iqr = q75 - q25
lower_bound = q25 - 1.5 * iqr
upper_bound = q75 + 1.5 * iqr
print(f"IQR outlier bounds: {lower_bound:.1f} - {upper_bound:.1f}")

outliers = real_times[(real_times < lower_bound) | (real_times > upper_bound)]
outlier_pct = (len(outliers) / len(real_times)) * 100
print(f"Outliers detected: {len(outliers)} deliveries ({outliers.tolist()} minutes)")
print(f"Percentage flagged as outliers: {outlier_pct:.1f}%")
print("Saved delivery_comparison_histogram.png, delivery_boxplot.png")