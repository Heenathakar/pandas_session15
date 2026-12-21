4.
<p>Confirm the strongest relationship in code: compute `corr(numeric_only=True)` on `taxi_sample`, print the pair of numeric columns with the highest absolute correlation ignoring the diagonal and any pair with `total`, and save a `sns.heatmap` as 'taxi_corr_check.png'. Push the notebook, both HTML reports and both PNGs to a new public repo 'taxi_trip_analysis' with folders notebooks, reports and data/processed, and a README.md.</p>


import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

# 1. Calculate correlation matrix
corr_matrix = taxi_sample.corr(numeric_only=True)

# 2. Keep only the upper triangle (ignore diagonal)
upper_triangle = corr_matrix.where(
    np.triu(np.ones(corr_matrix.shape), k=1).astype(bool)
)

# 3. Convert correlations into pairs
correlation_pairs = upper_triangle.stack()

# 4. Remove pairs containing the 'total' column
correlation_pairs = correlation_pairs[
    ~correlation_pairs.index.to_series().apply(
        lambda pair: 'total' in pair
    ).values
]

# 5. Find the pair with the highest absolute correlation
strongest_pair = correlation_pairs.abs().idxmax()
strongest_value = correlation_pairs.loc[strongest_pair]

print("Strongest relationship:", strongest_pair)
print("Correlation value:", round(strongest_value, 3))

# 6. Draw correlation heatmap
plt.figure(figsize=(10, 7))

sns.heatmap(
    corr_matrix,
    annot=True,
    cmap='coolwarm',
    fmt='.2f',
    vmin=-1,
    vmax=1
)

plt.title('Taxi Dataset Correlation Heatmap')
plt.tight_layout()

# 7. Save heatmap
plt.savefig('taxi_corr_check.png')
plt.show()

print("Heatmap saved successfully!")
