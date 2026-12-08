"""Exploratory cross-batch transfer of the return bit to the B25 register."""
import csv
import json
from pathlib import Path
from run import measure

root = Path(__file__).resolve().parent
fixture = json.loads((root/'bridge_input.json').read_text())
row = measure(fixture['p_return'],fixture['beta_gap'])
with (root/'transfer_T84.csv').open('w',newline='') as stream:
    writer = csv.DictWriter(stream, fieldnames=row,lineterminator='\n')
    writer.writeheader()
    writer.writerow(row)
assert max(row['energy_residual'],row['entropy_residual'])<1e-12
