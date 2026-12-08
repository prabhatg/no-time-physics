import json
from pathlib import Path
from apparatus import training,short_return

def save(name,record):
    Path(name).write_text(json.dumps(record,indent=2)+'\n')

if __name__=='__main__':
    save('short-records.json',training())
    if Path('id.txt').read_text().strip()=='T124':
        # Physically separate, three-unit calibration specimens; no long-route access.
        small=json.loads(Path('short-triple-devices.json').read_text())
        save('three-record.json',{label:{'earliest_probability':short_return(3,lam)[0]['frequency']}
                                for label,lam in small.items()})
