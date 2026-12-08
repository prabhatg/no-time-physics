"""Instrument technician exports records for short replicas only, from published T124."""
import csv,importlib.util,json,sys
from pathlib import Path
def main():
    root=Path(sys.argv[1])
    spec=importlib.util.spec_from_file_location('short_source_device',root/'apparatus.py')
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    settings=json.loads((root/'short-triple-devices.json').read_text())
    with open('replica-words.csv','w') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(['route','word','probability'])
        for alias,setting in sorted(settings.items()):
            for word,mass in mod.word_probabilities(3,setting):
                w.writerow([alias,''.join(map(str,word)),format(mass,'.15g')])
if __name__=='__main__':main()
