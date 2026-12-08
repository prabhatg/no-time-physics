from shared import save,read
v={r['case']:float(r['phase_rad']) for r in read('atom-records.csv')};scores=[]
for r in read('predictions.csv'):
    y=v[r['case']];e=abs(float(r['forecast_rad'])-y)
    assert float(r['band_lo_rad'])-1e-11<=y<=float(r['band_hi_rad'])+1e-11
    scores.append(dict(case=r['case'],intervals=r['intervals'],observed_rad=y,predicted_rad=float(r['forecast_rad']),abs_error=e,passed=int(e<.01)))
save('scores.csv',scores)
