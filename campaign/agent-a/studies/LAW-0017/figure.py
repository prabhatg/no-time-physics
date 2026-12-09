import json
from pathlib import Path
p=Path(__file__).resolve().parent
s=json.loads((p/"results.json").read_text())
parts=['<svg xmlns="http://www.w3.org/2000/svg" width="740" height="210"><rect width="100%" height="100%" fill="white"/><g font-family="sans-serif" fill="#17232a"><text x="14" y="24" font-size="17">Signed rotor–survival contrast per issued pair</text><path d="M370 41v145" stroke="#1d2835"/>']
for j,(group,row) in enumerate(zip(s["groups"][:3],s["measured"][:3])):
    value=row[-3]
    y=50+42*j
    width=abs(value)*2000
    x=370-width if value<0 else 370
    parts += [f'<text x="17" y="{y+17}">{group}</text>',f'<rect x="{x:.2f}" y="{y}" width="{width:.2f}" height="22" fill="#277781"/>',f'<text x="604" y="{y+17}">{value:+.6f}</text>']
(p/"figure.svg").write_text(''.join(parts)+'</g></svg>\n')
