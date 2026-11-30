import csv
import glob
import os
import re

output_file = 'data/raw/raw_data.csv'
txt_files = sorted(glob.glob('extracted numerical data/*.txt'))


# Sort files numerically by resistance first, then trial (e.g., 100_1 before 1000_1)
def sort_key(filepath):
  nums = [int(n) for n in re.findall(r'\d+', os.path.basename(filepath))]
  return nums if nums else [0]


txt_files = sorted(txt_files, key=sort_key)
print(f'Found {len(txt_files)} .txt files.\n')

total_rows = 0

with open(output_file, 'w', newline='', encoding='utf-8') as outfile:
  writer = csv.writer(outfile)
  writer.writerow(
      ['resistance_ohm', 'trial', 'frequency_hz', 'rms_voltage_mv']
  )

  for file_path in txt_files:
    filename = os.path.basename(file_path)
    # Extract the two numbers (variation and trial) safely using regex
    numbers = re.findall(r'\d+(?:\.\d+)?', filename)

    if len(numbers) < 2:
      print(f'[SKIPPED] {filename} -> Could not find 2 numbers in filename')
      continue

    resistance_ohm = numbers.pop(0)
    trial = numbers.pop(0)

    # Read file with encoding fallback
    lines = []
    for enc in ('utf-8', 'utf-16', 'latin-1'):
      try:
        with open(file_path, 'r', encoding=enc) as f:
          lines = f.readlines()
        break
      except UnicodeError:
        continue

    file_rows = 0
    for line in lines:
      cols = line.strip().split()
      if len(cols) < 2:
        continue

      try:
        # Pop first two items cleanly to avoid index issues
        freq_val = float(cols.pop(0))
        volt_val = float(cols.pop(0))

        # Convert Volts (e.g., 1.49192E-4) to millivolts
        rms_voltage_mv = round(volt_val * 1000, 8)
        writer.writerow([resistance_ohm, trial, freq_val, rms_voltage_mv])
        file_rows += 1
      except ValueError:
        # Automatically skips "Freq(Hz) V(V)" or any text header lines
        continue

    total_rows += file_rows
    print(
        f'[OK] {filename} -> Added {file_rows} rows (R={resistance_ohm},'
        f' Trial={trial})'
    )

print(f'\nDone! Wrote {total_rows} total rows into {output_file}')
