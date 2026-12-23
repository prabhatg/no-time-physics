"""Rebuild the prior-law screen in a checkout containing the earlier reports."""
from pathlib import Path
import hashlib,re
here=Path(__file__).resolve().parent
topics={'tidal':r'tidal|Love number|quadrupol|gravitational (atom|transit|polariz)|polarizability','wallspin':r'Jackiw|Rebbi|domain.wall fermion|Fermi.ball|spin.carrying|mass (dipole|kink)|centre of energy|center of energy|surface Dirac|topological insulator|Schiff','vortex':r'vortex|vortices|flux tube|Bogomol|Abelian.Higgs|Abrikosov|dual superconductor|Nambu.Goto|cosmic string|Regge trajectory', 'confinement':r'confinement|confining|color string|string break|\btension\b|area law', 'phaseCP':r'strong.CP|quark determinant|PQ.break|axion quality|Peccei|Nelson.Barr|neutron EDM', 'rotor':r'counter.?rotat|rotating (complex )?scalar|superfluid|chemical potential|Q.ball|rotor|internal rotation|fixed.charge|centrifugal', 'induced':r'induced gravity|dilaton|conformal frame|Brans.Dicke|scalar.tensor|Cassini|Einstein frame', 'spinlink':r'Einstein.Cartan|torsion (coupling|field)|contorsion|spin.spin|spin current|spin connection|spin.torsion|MacDowell|teleparallel|Wigner rotation|spin supplementary|Cartan geometry|internal rotation|rotational energy|Mathisson|Papapetrou|Stern.Gerlach','family':r'mass hierarch|family mass|flavor mix|lepton mass|charged lepton|Yukawa (hierarch|matrix)|Koide|generation index|family pattern','holonomy':r'holonomy|commutator loop|MacDowell|pure.connection|Plebanski|Urbantke|Wilson loop|Cartan connection|Hosotani|non.commuting (rotations|gates)','massgap':r'curvature.induced|effective mass|tidal charge|Weyl invariant|Kretschmann|rest.energy gap','area':r'plebanski|Urbantke|area metric|simplicity constraint|tetrad|coframe|bivector|self.dual two.form|spin connection|Palatini|Einstein.Cartan','ring':r'vorton|cosmic string|gravitomagnetic|frame.dragging|self.force|binding stress','loop':r'winding|vorton|Hopf|skyrm|topological|sine.gordon|soliton|vortex|knot|compact phase|quantized circulation|wound|Nambu.Goto','stability':r'Derrick|phase slip|zero mode|geon|breathing|conserved stress|Laue|virial|chiral ring','bond':r'quantum bond|bond energy|two.port|polaron|tight.binding|Compton clock|recoil|Compton frequency|lattice particle|clockwork|coupled.mode','dephasing':r'Milburn|Gambini|decoher|dephas|clock noise|clock uncertainty|Ramsey|Hahn echo|random time','binding':r'virial|von Laue|binding energy|Poincaré stress|mass defect','neutrino':r'neutrino|KamLAND|Daya Bay|IceCube',"ray":r"lattice gas|collision|streaming|staggered|CFL|Ward identity|Cherenkov|pulse stress|conserved source|worldline","helicity":r"helicity|fracton|symmetric curl|double copy|Weyl tensor|Cotton tensor|transverse.trace|rank.two gauge|polarizations|Bianchi","drift":r"position invariance|redshift|clock drift|fine.structure|Yb\+|Lange et|Ashby","exchange":r"exchange rule|compact dimension|clockwork|mass gap|Kaluza|scalar gravity|frame.dragging|gravitomagnetic|dilatation|scale symmetry","affine":r"affine.connection|purely affine|eddington|palatini|metric.affine|ricci.determinant","feedback":r"backreaction|improvement|nonminimal|non.minimal|curvature coupling|field redefinition","metric":r"disformal|scalar.tensor|relational clock|conformal frame|clock rate|operational metric",'order':r'order.independen|causal invarian|refoliat|commuting update|path.independen|confluen|update order|causal order',
        'current':r'energy.current|energy flux|energy dipole|boost law|moment of energy|current conserv|conserved current',
        'cone':r'limiting speed|common speed|shared speed|characteristic cone|light cone|birefringen|born.infeld|common cone|common geometry',
        'gravity':r'higuchi|yukawa|randall.sundrum|inverse.square|torsion.balance|graviton|spin.two|spin.2',
        'clocks':r'phase scale|clock rate|time dilation|distance.*relay|reciprocal pulse|synchroni'}
exceptions={14:'../../proposals/LAW-0014/README.md',29:'../LAW-0029/localization/README.md',31:'../LAW-0031/report.md'}
rows=['law\tsource\tsha256\ttopics']
for i in range(1,458):
    if i==30:
        rows.append('0030\thttps://github.com/prabhatg/no-time-physics/issues/65\tissue only\tthermal forecast')
        continue
    path=exceptions.get(i,'../LAW-%04d/README.md'%i)
    if not (here/path).is_file():
        path='../LAW-%04d/result.md'%i
    data=(here/path).read_bytes()
    hits=','.join(n for n,rx in topics.items() if re.search(rx,data.decode(),re.I)) or '-'
    rows.append('%04d\t%s\t%s\t%s'%(i,path,hashlib.sha256(data).hexdigest(),hits))
Path('prior.tsv').write_text('\n'.join(rows)+'\n')
for name in topics:
    print(name,sum(name in line.split('\t')[-1].split(',') for line in rows[1:]))
