import json
from pathlib import Path
p=Path(__file__).resolve().parent
s=json.loads((p/"results.json").read_text())
v=s["normalized"]
parts=['<svg xmlns="http://www.w3.org/2000/svg" width="680" height="218"><rect width="100%" height="100%" fill="white"/><g fill="#1c2022" font-family="sans-serif"><text x="12" y="24" font-size="18">Signed change of clock-rate contrast (normalized)</text><path stroke="#555" d="M365 34v165"/>']
for y,(i,label) in enumerate(((1,"Bank quarter-turn"),(4,"Exchange reference axes"),(5,"Diametric sham"),(7,"Ballast twin"))):
    value=v[2*i];width=abs(value)*3000;x=365-width if value<0 else 365
    parts.extend([f'<text x="12" y="{64+y*40}">{label}</text>',f'<rect x="{x:.2f}" y="{48+y*40}" width="{width:.2f}" height="18" fill="#357f85"/>',f'<text x="550" y="{64+y*40}">{value:+.6f}</text>'])
(p/"figure.svg").write_text(''.join(parts)+'</g></svg>\n')
