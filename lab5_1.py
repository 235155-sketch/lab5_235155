import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

np.random.seed(42)
rolls = np.random.randint(1, 7, size=1000)

print("First 10 rolls:", rolls[:10])

faces, counts = np.unique(rolls, return_counts=True)
summary_df = pd.DataFrame({
    "Face": faces,
    "Count": counts,
    "Empirical P": counts / 1000,
    "Theoretical P": np.full(len(faces), 1 / 6)
})

print(summary_df.to_string(index=False, float_format=lambda x: f"{x:.4f}"))

plt.figure(figsize=(7, 4))
plt.hist(rolls, bins=np.arange(0.5, 7.5, 1), edgecolor="black", color="steelblue")
plt.xticks([1, 2, 3, 4, 5, 6])
plt.xlabel("Die Face")
plt.ylabel("Frequency")
plt.title("1000 Rolls of a Fair Six-Sided Die")
plt.tight_layout()
plt.savefig("die_rolls.png")
print("Saved die_rolls.png")