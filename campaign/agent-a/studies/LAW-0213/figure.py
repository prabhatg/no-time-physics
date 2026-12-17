print("""<svg xmlns="http://www.w3.org/2000/svg" width="880" height="332" viewBox="0 0 880 332">
<rect width="880" height="332" fill="#f7fafc"/>
<g font-family="sans-serif" fill="#122739">
<text x="30" y="38" font-size="23" font-weight="bold">One spectrum, two response tests</text>
<text x="30" y="67" font-size="16">Paired inverse change, conditional on passing the propagator test</text>""")
for y,t,x,col in [(111,"Required at upper momentum",.05,"#225576"),(179,"Maximum allowed by the bound",.048842595,"#b84831")]:
    print(f'<text x="30" y="{y}" font-size="16">{t}</text><rect x="305" y="{y-18}" width="{x*8800:.4f}" height="25" fill="{col}"/><text x="759" y="{y}" font-size="16" font-weight="bold">{x:.6f}</text>')
print("""<path d="M745 87 V203" stroke="#122739" stroke-dasharray="4 3"/>
<text x="30" y="241" font-size="17" font-weight="bold">The mismatch survives a 1% momentum tolerance at each crossing.</text>
<text x="30" y="271" font-size="15">Assumes a fixed photon contribution, positive matter, and one event per stress mark.</text>
<text x="30" y="297" font-size="15">Two marks per event admit counterexamples when the particle and charge constraints are removed.</text>
</g></svg>""")
