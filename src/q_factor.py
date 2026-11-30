# calculate q factor

import pandas as pd

data = pd.read_csv('data/processed/resonance_analysis_results.csv')

data['q_factor'] = data['f_0_hz'] / data['bandwidth_hz']

data.to_csv('data/processed/q_factor_results.csv', index=False)

print(data)
print("Q factor calculation complete. Results saved to 'data/processed/q_factor_results.csv'.")
