"""Render the one-page research card. Debian DejaVu Sans 2.37."""
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import registerFont,stringWidth
for f,s in [('r',''),('b','-Bold')]:
    registerFont(TTFont(f,'/usr/share/fonts/truetype/dejavu/DejaVuSans'+s+'.ttf'))
c=Canvas('card.pdf',pagesize=(840,1160),invariant=1)
c.setTitle('LAW-0262 | One field, two force tests')
ink='#122840';teal='#006C68';soft='#E9F4F2';orange='#9D431D'
def rect(x,y,w,h,color):
    c.setFillColor(color);c.rect(x,1160-y-h,w,h,fill=1,stroke=0)
def write(x,y,s,size=13,font='r',color=ink,end=805):
    assert stringWidth(s,font,size)<=end-x,(s,stringWidth(s,font,size),end-x)
    c.setFillColor(color);c.setFont(font,size);c.drawString(x,1160-y,s)
def para(y,lines):
    for s in lines.splitlines():write(40,y,s);y+=19
def head(y,s):
    write(40,y,s,16,'b',teal)
rect(0,0,840,133,ink)
write(40,32,'TIME IN PHYSICS     /     LAW–0262                                         THEORY CARD     •     17 DEC 2026',13,'b','#82DCD3')
write(38,76,'One complex field, two force tests',33,'b','#FFFFFF')
write(40,107,'One color sector   /   Effective theory   /   Gauge extension conditional   /   Manuscript on hold',15,'r','#FFFFFF')
head(167,'01    Action and field content    ·    natural units, GeV')
para(192,"""S = ∫√−g [M²R/2 − |∂Φ|²/2 − G⁴(1−qz−(1−q)z²)² − ΛE] + ∫√−g̃ [ℒSM + ℒnew − J].
Φ = X+iY = r exp(iθ), z = r²/f², q = bf²/(4M²), g̃ = A²g, ln A = βY/M. Einstein spin two is supplied.
SM gauge fields, Higgs, three families and measured couplings are inputs. The radial field inflates.
The phase is the axion and carries the scalar force. The scalaron identification is a coupling ansatz.
ℒnew has Dirac kinetic terms, −Φ[ℓ+(mD/f−ℓ)z] D Dᶜ + h.c. and Higgs mixing κ to SM quarks.
D is (3,1,−1/3). Cold QCD gives χ(1−cos θ) at r=f. Near zero match slope −SℓX, never count twice.
J includes a matter vacuum counterterm. ΛE independently adjusts the total cold energy density.""")
head(353,'02    Parameter ledger    ·    one-sector reference')
para(378,"""External   M = 2.435×10¹⁸, proton mass .938272, χ¹⁄⁴ = .0755 ± .0005, condensate S = .001 GeV³.
Assumed   β = 1/√6, f² = M mₚ, unit color winding, CP alignment, mD = 60 TeV, κ = 10⁻⁸, no copy.
Matched   G = 1.55585 PeV, b = .017554, ℓ = 2.0071×10⁻¹² for scalar power 2.1×10⁻⁹, tilt .965
and pivot 32.94 e-folds. Cold |J|¹⁄⁴ < 42.31 MeV for |θ| < 10⁻¹⁰. ΛE fitted. No protection found.
Derived   f = 1.512×10⁹, radial mass ≈ 9.06 TeV. Assume canonical fields, FLRW and a prepared roll.
Count   3 inflation matches + S + 2 carrier choices + 2 vacuum terms. Two fixed relations impose extra
restrictions. Three independent cold targets below. The mass and range are one target. SM inputs,
initial state, plasma functions and UV subtractions are external. No global degrees of freedom claimed.""")
head(554,'03    Measurements    ·    predictions conditional on both relations')
rows=[
('Observable','Prediction or screen','Reference sensitivity and gap'),
('Force strength','α = 2β² = 1/3','Lee absolute contour ≈ .366 at 52.32 μm, 1.10×'),
('Range / mass','52.32 μm / 3.77 meV','≈ 1.3% range error from χ. Halo fraction unknown.'),
('Solar photons','9.63 or 5.74 × 10⁻¹³ GeV⁻¹','CAST 5.8×10⁻¹¹, 60× or 101×. IAXO ≈ 4× or 7×.'),
('Relativistic energy','ΔN_eff ≈ .052 or .025','ACT combination σ ≈ .11, about 2.1× or 4.4×'),
('Split relic','Ωh² ≈ .1125 at 1.10 TeV','Planck .120 ± .001. Rate uncertainty dominates.'),
('Nuclear recoils','Loop scale ≲ 10⁻⁴⁸ cm²','LZ comparison ≈ 10⁻⁴⁶, gap of order 100× or more')]
for i,row in enumerate(rows):
    top=570+30*i
    rect(36,top,768,30,ink if not i else soft if i%2 else '#F5F7FA')
    for x,s,e in zip([44,210,437],row,[207,434,802]):
        write(x,top+20,s,12.3,'b' if not i or x==44 else 'r','#FFFFFF' if not i else ink,e)
head(816,'04    Optional gauge and relic extension    ·    selected after the scan')
para(842,"""Add bare D₂ at 37.123 PeV, bare Q (3,2,1/6) with mQ = mD = 45 TeV, odd L (1,2,−1/2) with
mass mL Φ/f and odd Majorana singlet N at G. Use yN L H N on the phase-neutral chirality, yN = .32.
Colored states decay via independent κ mixings. Extra parity is assumed. E/N changes from 2/3 to 8/3.
Four new continuous slots (mD₂, mQ, mL, yN) reduce to three with the mass tie. D₂ fits the gauge gap,
L targets the relic, yN selects the splitting (1.99 MeV). Neither gauge alignment nor abundance is blind.
Two-loop gap +.050 at 6.55×10¹⁵ GeV. Unknown high thresholds, radiative stability and proton decay
prevent a unification claim. Thermal estimates assume equilibrium, a smooth reservoir and grey opacity.""")
rect(36,988,768,104,'#FCF0E7')
write(48,1013,'Claims to leave withdrawn',15,'b',orange)
for i,s in enumerate(['First return fragments. No certified strings, complete thermal history or universal axion relic ceiling.',
'Unsplit Dirac dark matter and tested cogenesis fail. Gauge groups, families and Born rule remain inputs.',
'Time and length ratios survive rescaling. A metric with identical records survives every sector.']):
    write(48,1036+i*19,s,13)
write(40,1120,'Sources and conventions     LAW–0262   /   README.md   •   joint.md   •   gauge.md   •   audit.md',12,'b',teal)
write(40,1140,'Lee Table 11.4   /   CAST 2406.16840   /   ACT 2503.14454   /   Planck 1807.06209   /   LZ 2410.17036',11)
c.showPage();c.save()
