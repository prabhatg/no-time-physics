import io
import csv
import json
import os
import subprocess
import sys
import time
from pathlib import Path
from make119 import ROOT,prepare,score
from make_later import prepare as prepare_later,score as score_later
workspace=ROOT.parent
import sys
if len(sys.argv) != 2:
    raise SystemExit("Supply one verified continuation batch number as an argument.")
for batch in [119,124,129,134]:
    if batch != int(sys.argv[1]):
        continue
    if (ROOT/f'B{batch}.json').exists():
        continue
    prior=batch-1
    verified=workspace/'publish'/f'verified-B{prior}.json'
    while True:
        try:
            v=json.loads(verified.read_text())
            head=subprocess.check_output(['git','-C',str(workspace/'repo'),'rev-parse','HEAD'],text=True).strip()
            if len(v['original_archives'])==5 and head==v['commit']:
                break
        except (FileNotFoundError,json.JSONDecodeError,KeyError):
            pass
        time.sleep(2)
    doc=subprocess.check_output(['git','-C',str(workspace/'repo'),'show',f'{head}:docs/B{prior}.md'],text=True)
    prior_rows=[p.strip() for p in doc.split('\n\n') if p.strip() and not p.startswith(('#','|','['))]
    find=next((p for p in prior_rows if len(p)>35),doc.splitlines()[0].lstrip('# '))
    print(f'B{prior} verified at {head}; read {doc.splitlines()[0]}',flush=True)
    if batch==119:
        prepare()
        score()
    else:
        # Choose one additional held-out route keyed to the preceding physical contrast. Words
        # added here are new conditions absent from the base test arrays. Selection happens
        # before any current-batch forecast or evaluation. Keep the full decision in protocol.
        themes={
          124:'Test a closed exchange followed by a reversed memory coupling. Track the final spin and both local energies even if the preceding aggregate constraint passes.',
          129:'Choose a complete trap revolution under a finite applied force. The force leaves zero final classical displacement on this path even though the spin can acquire a phase.',
          134:'Select an equal-magnitude pair of perpendicular kicks under the same pump gain. The gain-axis control fixes one displacement; the orthogonal read can discriminate the scalar law.'
        }
        motivate=f'B{prior} ({head[:12]}) reported: “{find[:700]}”\n\n{themes[batch]}'
        track={124:'G395',129:'T346',134:'T358'}[batch]
        path=f'experiments/{track}/paths.csv'
        csv_text=subprocess.check_output(['git','-C',str(workspace/'repo'),'show',f'{head}:{path}'],text=True)
        raw=next(row for row in csv.DictReader(io.StringIO(csv_text)) if row['status']=='returned' and .18<=abs(float(row['actuator_J1']))<=2.40)
        j=float(raw['actuator_J1'])
        drive=j/.8
        # An actual previous observable selects one of two different pulse topologies.
        # Branches are fixed before reading the new population outputs.
        if batch==124:
            prevfile='experiments/T323/scores.csv'
            prevcase='reverse'; field='funded_conditional'
            val=float(next(rr[field] for rr in csv.DictReader(io.StringIO(subprocess.check_output(
                ['git','-C',str(workspace/'repo'),'show',f'{head}:{prevfile}'],text=True))) if rr['case']==prevcase))
            choose=val<-.10
            word=[(0,drive,.78),(.55,0,-.78),(0,-drive,.31)] if choose else [(0,drive,.58),(0,-drive,.58),(.55,0,.58)]
            criterion='If signed reversed-loop Ramsey y < −0.10, reverse the memory coupling on recontact; otherwise retain one mixing polarity and change only drive sign.'
        elif batch==129:
            prevfile='experiments/T336/scores.csv'
            prevcase='unmix-echo'; field='rival_error'
            val=float(next(rr[field] for rr in csv.DictReader(io.StringIO(subprocess.check_output(
                ['git','-C',str(workspace/'repo'),'show',f'{head}:{prevfile}'],text=True))) if rr['case']==prevcase))
            choose=val>.03
            word=[(drive,.19),(0,.19),(-drive,3.141592653589793)] if choose else [(drive,.19),(0,.19),(-drive,.19)]
            criterion='If the absorbing-mode contrast error exceeds 0.03 on the prior unmix echo, hold the restoring drive for a half turn to let the trap return momentum during the pulse. Otherwise test a short symmetric correction at the same latency.'
        else:
            prevfile='experiments/T348/scores.csv'
            prevcase='full-turn'; field='latent'
            val=float(next(rr[field] for rr in csv.DictReader(io.StringIO(subprocess.check_output(
                ['git','-C',str(workspace/'repo'),'show',f'{head}:{prevfile}'],text=True))) if rr['case']==prevcase))
            choose=abs(val)>.10
            word=([(drive,0,.42,.77),(0,drive,.42,.77),(-drive,0,.42,.77),(0,-drive,.42,.77)]
              if choose else [(drive,0,.42,.77),(-drive,0,.42,.77),(0,drive,.42,.77),(0,-drive,.42,.77)])
            criterion='If the magnitude of a closed finite-pulse Ramsey y exceeds 0.10, select the enclosed-area squeezed loop; otherwise use the adjacent-inverse zero-area control at matched pulses.'
        design={batch:word}
        motivate+=f' Prior {prevcase} in {prevfile} gave {field}={val:.9g}. {criterion} This selected the {"first" if choose else "second"} branch before opening these holdouts.'
        from make_later import case
        extra=case('returned-actuator-feed',design[batch])
        source=dict(source_commit=head,path=path,source_case=raw['case'],field='actuator_J1',signed_impulse=j,
                     decision_input=dict(path=prevfile,case=prevcase,field=field,value=val,criterion=criterion,first_branch_chosen=choose),
                     source_selection='first returned CSV row with 0.18 <= |actuator_J1| <= 2.40',
                     mapped_signed_drive=drive,transducer='one source impulse unit = one p0, drive = signed impulse / 0.80')
        prepare_later(batch,motivate,extra,source)
        score_later(batch)
    print(f'Scored B{batch}: '+str(ROOT/f'B{batch}.json'),flush=True)
