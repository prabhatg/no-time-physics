from pathlib import Path
import csv, json
ROOT=Path(__file__).resolve().parent
def load_cases():
    return json.loads((ROOT/'inputs.json').read_text())['cases']
def write_rows(path,rows):
    with open(path,'w',newline='') as handle:
        writer=csv.DictWriter(handle,fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
