import json
from pathlib import Path
p=Path(__file__).resolve().parent
s=json.loads((p/"results.json").read_text())["readings"]
parts=['<svg xmlns="http://www.w3.org/2000/svg" width="700" height="220"><rect width="100%" height="100%" fill="white"/><g font-family="sans-serif" fill="#17232a"><text x="14" y="25" font-size="17">Probability per issued preparation at the third return</text>']
for j,(key,name) in enumerate([("two-mixes-null","zero pair phase"),("two-mixes-active","π/2 pair phase")]):
    for k,reader in enumerate(["negative port","latch click"]):
        y=45+(2*j+k)*38
        value=s[key][k]
        parts += [f'<text x="14" y="{y+15}">{name}, {reader}</text>',
                  f'<rect x="250" y="{y}" width="{value*480:.3f}" height="18" fill="{("#318a8d","#a95d3e")[k]}"/>',
                  f'<text x="{257+value*480:.3f}" y="{y+15}">{value:.5f}</text>']
(p/"figure.svg").write_text(''.join(parts)+'</g></svg>\n')
