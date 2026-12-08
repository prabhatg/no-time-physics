import csv
def calibration(link,arm,pilot_rows=None):
    rows=pilot_rows if pilot_rows is not None else list(csv.DictReader(open('pilots.csv')))
    rows=[r for r in rows if r['link']==link]
    s=[r for r in rows if r['species']=='stored']
    h=[r for r in rows if r['species']=='heat']
    rho=(float(s[-1]['receiver_stamp'])-float(s[0]['receiver_stamp']))/(float(s[-1]['source_send'])-float(s[0]['source_send']))
    def roundtrip(r):return float(r['source_return'])-float(r['source_send'])
    if arm=='reciprocal':delta=(roundtrip(h[0])-roundtrip(s[0]))/2
    elif arm=='paired':delta=(float(h[0]['receiver_stamp'])-float(s[0]['receiver_stamp']))/rho
    else:raise ValueError(arm)
    return delta
