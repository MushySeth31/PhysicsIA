import math
import statistics

def analyse_measurement(name, readings, resolution):
    n = len(readings)

    mean = statistics.mean(readings)
    sd = statistics.stdev(readings)
    se = sd / math.sqrt(n)

    accuracy_limit = 0.003 * abs(mean) + 2 * resolution

    su = accuracy_limit / math.sqrt(3)

    u = math.sqrt(se**2 + su**2)

    U = 2 * u

    print(f"\n{name}")
    print("-" * 35)
    print(f"Number of readings: {n}")
    print(f"Mean:                {mean:.6f}")
    print(f"Standard deviation:  {sd:.6f}")
    print(f"Type A uncertainty:  {se:.6f}")
    print(f"Accuracy limit:      ±{accuracy_limit:.6f}")
    print(f"Type B uncertainty:  {su:.6f}")
    print(f"Combined uncertainty:{u:.6f}")
    print(f"Expanded uncertainty:±{U:.6f} (k=2)")
    print("-" * 35)
