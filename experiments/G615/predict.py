import json
from pathlib import Path
from model import predicted
cases=json.loads(Path('inputs.json').read_text())['cases']
forecasts={c['name']:{'candidate':predicted(c),'rival':predicted(c,True)} for c in cases}
Path('forecasts.json').write_text(json.dumps(forecasts,indent=2)+'\n')
