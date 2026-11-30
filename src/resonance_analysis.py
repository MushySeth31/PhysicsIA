# identify resonance and half-power frequencies

import pandas as pd
import numpy as np

data = pd.read_csv('data/processed/processed_data.csv')

def interpolate_frequency(f_a, f_b, v_a, v_b, target_voltage):
    return f_a + (target_voltage - v_a) * (f_b - f_a) / (v_b - v_a)

def analyse_resonance(group):
    group = group.sort_values(by='frequency_hz').reset_index(drop=True)

    frequencies = group['frequency_hz'].to_numpy()
    voltages = group['mean_voltage_mv'].to_numpy()

    peak_index = np.argmax(voltages)

    f0 = frequencies[peak_index]
    vmax = voltages[peak_index]

    v_half = vmax / np.sqrt(2)

    lower_side = group.iloc[:peak_index + 1]
    upper_side = group.iloc[peak_index:]

    lower_crossing = None

    for i in range(len(lower_side) - 1):
        v_a = lower_side.iloc[i]['mean_voltage_mv']
        v_b = lower_side.iloc[i + 1]['mean_voltage_mv']

        if v_a <= v_half <= v_b:
            lower_crossing = interpolate_frequency(
                lower_side.iloc[i]['frequency_hz'],
                lower_side.iloc[i + 1]['frequency_hz'],
                v_a,
                v_b,
                v_half
            )
            break

    upper_crossing = None

    for i in range(len(upper_side) - 1):
        v_a = upper_side.iloc[i]['mean_voltage_mv']
        v_b = upper_side.iloc[i + 1]['mean_voltage_mv']

        if v_a >= v_half >= v_b:
            upper_crossing = interpolate_frequency(
                upper_side.iloc[i]['frequency_hz'],
                upper_side.iloc[i + 1]['frequency_hz'],
                v_a,
                v_b,
                v_half
            )
            break

    if lower_crossing is None or upper_crossing is None:
            raise ValueError(
                f"Half-power frequency not found for resistance {group['resistance_ohm'].iloc[0]} ohms. Extend the frequency scan."
            )

    bandwidth = upper_crossing - lower_crossing

    return pd.Series({
        "f_0_hz": f0,
        "v_max_mv": vmax,
        "v_half_mv": v_half,
        "f1_hz": lower_crossing,
        "f2_hz": upper_crossing,
        "bandwidth_hz": bandwidth
    })

results = data.groupby("resistance_ohm").apply(analyse_resonance, include_groups=False).reset_index()

results.to_csv('data/processed/resonance_analysis_results.csv', index=False)

print(results)
print("Resonance analysis complete. Results saved to 'data/processed/resonance_analysis_results.csv'.")
