# Plot and graph the resonance curves, ideal and nonideal q-factor, and experimental q-factor

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


processed = pd.read_csv('data/processed/processed_data.csv') 
summary = pd.read_csv('data/processed/q_factor_results.csv')

for _, results in summary.iterrows():
    resistance = results['resistance_ohm']

    group = processed[processed['resistance_ohm'] == resistance].sort_values(by='frequency_hz')

    frequencies = group['frequency_hz']
    voltages = group['mean_voltage_mv']

    f0 = results['f_0_hz']
    vmax = results['v_max_mv']
    v_half = results['v_half_mv']
    f1 = results['f1_hz']
    f2 = results['f2_hz']

    plt.figure(figsize=(10, 6))
    
    plt.plot(frequencies, voltages, marker='o', markersize=4, label='Mean measured voltage')

    plt.scatter([f0], [vmax], color='red', label='Resonance frequency (f0)', zorder=5)

    plt.axhline(y=v_half, color='green', linestyle='--', label='Half-power voltage (Vmax/√2)')

    plt.scatter([f1, f2], [v_half, v_half], color='purple', label='Half-power frequencies (f1, f2)', zorder=5)

    plt.axvline(x=f0, color='purple', linestyle=':', alpha=0.7)

    plt.axvspan(
        f1,
        f2,
        color="orange",
        alpha=0.12,
        label="Bandwidth"
    )

    plt.title(
        f"Resonance Curve - {resistance:g} ohm"
    )
    plt.xlabel("Frequency (Hz)")
    plt.ylabel("Voltage across resistor (mV)")
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()

    plt.savefig(f"figures/resonance_curve_{resistance:g}_ohm.png", dpi=300)

    plt.close()


summary = summary.sort_values("resistance_ohm")

resistances = summary["resistance_ohm"]
q_factor = summary["q_factor"]  

# Nominal values
L_ideal = 20e-3
C_ideal = 0.47e-6

# Measured values
L_measured = 22.1754e-3
C_measured = 0.469990e-6

ESR = 11.0374
attenuator = (10000*100)/(10000+100)

R_parasitic = ESR + attenuator

R_smooth = np.linspace(
    resistances.min(),
    resistances.max(),
    300
)

Q_ideal = np.sqrt(L_ideal / C_ideal) / R_smooth # Ideal quality factor (RLC only)
Q_nonideal = np.sqrt(L_measured / C_measured) / (R_smooth + R_parasitic) # Theoretical quality factor of the circuit experiment

plt.figure(figsize=(10, 6))

plt.scatter(resistances, q_factor, color='blue', label='Experiment Q factor', s=60)
plt.scatter(resistances, np.sqrt(L_ideal / C_ideal) / resistances, color='blue', marker='D', label='Theoretical Q factor', s=60)

plt.plot(R_smooth, Q_ideal, color='green', linestyle='-', label='Ideal Q factor (L=20mH, C=0.47µF)')
plt.plot(R_smooth, Q_nonideal, color='red', linestyle='--', label='Non-ideal Q factor (L=22.1754mH, C=0.469990µF, R_parasitic=' + str(R_parasitic) + 'Ω)')

plt.title("Quality Factor against Resistance")
plt.xlabel("Resistance (Ω)")
plt.ylabel("Quality Factor (Q)")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()

plt.savefig("figures/q_factor_vs_resistance.png", dpi=300)

plt.close()

print("Plots generated and saved in the 'figures' directory.")
