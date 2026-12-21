1.
<p>Load seaborn's `taxis` dataset in a notebook named 'taxi_autoeda.ipynb', take 3000 random rows with `random_state=42` as `taxi_sample`, print its shape, and generate a ydata-profiling (formerly Pandas Profiling) report titled 'Taxi Trips Profile' saved as 'taxi_profile.html'. Hint: Install with `pip install ydata-profiling` and import `ProfileReport` from `ydata_profiling`.</p>


import seaborn as sns
from ydata_profiling import ProfileReport

# 1. Load Seaborn taxis dataset
taxi = sns.load_dataset('taxis')

# 2. Take 3000 random rows
taxi_sample = taxi.sample(n=3000, random_state=42)

# 3. Print dataset shape
print("Taxi Sample Shape:", taxi_sample.shape)

# 4. Generate profiling report
profile = ProfileReport(
    taxi_sample,
    title='Taxi Trips Profile'
)

# 5. Save report as HTML
profile.to_file('taxi_profile.html')

print("Taxi profiling report saved successfully!")
