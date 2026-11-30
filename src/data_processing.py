# import csv, calculate mean, standard deviation, standard error

import pandas as pd
import numpy as np

raw = pd.read_csv('data/raw/raw_data.csv')

required_columns = ["resistance_ohm", "trial", "frequency_hz", "rms_voltage_mv"]

assert all (column in raw.columns for column in required_columns), "Missing required columns in the raw data."
assert not raw[required_columns].isnull().any().any(), "Missing values found in the required columns."

grouped = raw.groupby(["resistance_ohm", "frequency_hz"])["rms_voltage_mv"]

processed = grouped.agg(
    mean_voltage_mv = "mean",
    std_voltage_mv = "std",
    n = "count"
).reset_index()

processed["se_voltage_mv"] = processed["std_voltage_mv"] / np.sqrt(processed["n"])

processed.to_csv('data/processed/processed_data.csv', index=False)

print(processed)
print("Data processing complete. Processed data saved to 'data/processed/processed_data.csv'.")
