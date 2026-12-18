print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 280" font-family="sans-serif" fill="#132e44"><rect width="820" height="280" fill="#f8fafb"/>')
print('<text x="22" y="29" font-size="18" font-weight="bold">Reflection test at N = 16</text>')
for h in range(-7,8,2):
    x=370+h*32
    print(f'<text x="{x}" y="65" font-size="14" text-anchor="middle">{h}</text>')
print('<path d="M370 44 V244" stroke="#556474" stroke-dasharray="5 4"/><text x="370" y="65" text-anchor="middle">0</text>')
for i,(title,sites,label) in enumerate([('θA · A',[-1,1],'0'),('θB · B',[-7,-5,-3,3,5,7],'0'),('θA · B',[-1,3,5,7],'nonzero')]):
    y=102+58*i
    print(f'<text x="22" y="{y+5}">{title}</text><path d="M115 {y} H625" stroke="#bccad3"/><text x="660" y="{y+5}" font-weight="bold">{label}</text>')
    for h in sites:
        x=370+32*h
        print(f'<circle cx="{x}" cy="{y}" r="9" fill="'+('#b85024' if h<0 else '#007873')+'"/>')
print('<text x="22" y="268" font-size="13">Dots mark old-tip heights. The center lies another half step outward. Values are fixed-K strong limits.</text></svg>')
