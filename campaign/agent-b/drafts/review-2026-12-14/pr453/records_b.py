# Recount LAW-0209 records/detectors.csv independently of summary.py
import csv, sys, collections
rows = list(csv.DictReader(open(sys.argv[1])))
print("rows:", len(rows))
c = collections.Counter()
for r in rows:
    w = r['window']
    c[(w,'n')] += 1
    for k in ('time','arm','both'):
        if r[k] == '1': c[(w,k)] += 1
        if r[k] == '-1': c[(w,k+'_blank')] += 1
for w in sorted({k[0] for k in c}):
    print(f"window {w}: rows {c[(w,'n')]}, time {c[(w,'time')]}, arm {c[(w,'arm')]}, both {c[(w,'both')]}, blanks time {c[(w,'time_blank')]} arm {c[(w,'arm_blank')]}")
# is 'both' exactly time AND arm?
bad = sum(1 for r in rows if (r['both']=='1') != (r['time']=='1' and r['arm']=='1'))
print("rows where both != time AND arm:", bad)
