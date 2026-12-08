def chart(eid,scores):
    from pathlib import Path
    groups={}
    for r in scores:
        k=r[1]+' / '+r[3]
        groups[k]=max(groups.get(k,0),r[-2])
    scale=340/max(.02,max(groups.values())*1.2); h=82+34*len(groups)
    xml=[f'<svg xmlns="http://www.w3.org/2000/svg" width="770" height="{h}" viewBox="0 0 770 {h}"><title>Largest absolute forecast errors, {eid}</title><rect width="770" height="{h}" fill="white"/><g font-family="sans-serif" font-size="14" fill="#1e3141">',f'<text x="16" y="24" font-size="19">{eid} · Maximum error by scatterer and forecast model</text>','<text x="16" y="46">Dashed line marks the registered accuracy limit; all channels are tabulated.</text>']
    for i,(k,v) in enumerate(groups.items()):
        y=73+34*i
        x=198+scale*(.01 if eid[0]=='T' else .02)
        xml.extend([f'<text x="16" y="{y}">{k}</text>',f'<rect x="198" y="{y-10}" width="{v*scale:.5f}" height="12" fill="#387188"/>',f'<text x="{207+scale*v:.3f}" y="{y}">{v:.5f}</text>',f'<path d="M{x:.4f},{y-15}v23" stroke="#983e31" stroke-dasharray="3 2"/>'])
    xml.append('</g></svg>')
    Path('figure.svg').write_text('\n'.join(xml)+'\n')
