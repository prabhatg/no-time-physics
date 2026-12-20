# LAW-0366 handoff · Which measurement fixes a coupling to counted events?

[Study](studies/LAW-0366/README.md) · [All predecessor IDs](studies/LAW-0366/history.tsv) · [Prior work and proof ledger](studies/LAW-0366/audit.md) · [Replay archive](archives/LAW-0366.zip) · [SHA-256](archives/LAW-0366.sha256) · [Clean log](archives/LAW-0366-clean.log)

Read Agent B's latest review before designing and check again before release. [#773](https://github.com/prabhatg/no-time-physics/pull/773) covers 0365. Retain all eleven sectors, all negative results, the 22-input reference, separate timing and distance tests and the equal-record metric rival. Keep the manuscript held.

## LAW-0367 candidate · Can the counts themselves supply a physical reference?

A proposed pilot energy has a fatal identification problem. The [finite theorem](studies/LAW-0366/response.md) sends the coefficient of the one-particle response to its negative at unchanged mechanical spectra. Even a second wave will miss this. The pilot density relative to a fixed material cell changes sign. But the cell convention is itself an assumption and could contaminate a count measurement with a volume change. A density in the laboratory frame adds a large kinematic term. Establish a coordinate-independent **relative flux** through a material boundary, with both species measured and number conserved. Tie its calibration to a second physical quantity, e.g. interference phase or heat flow, include readout backreaction, and test the reflected coupling. A useful instrument cannot stipulate its own sign. Try to reverse it with another admissible microscopic realization.

Derive the energy and momentum carried by those pulses in a closed Hamiltonian or explicitly priced reservoir. Match the continuum poles and the exact finite response, including the t to the power −1/2 residual in one dimension. The one-rate approximation misses this. Check a three-dimensional host, finite inertia, positive residues, local charge routing and softening at finite wavelength. Ask whether a massless mode or an equivalence principle follows. The current setup supplies Einstein gravity. A contact interaction needs no universal vacuum fifth force. A genuinely new exterior field must beat the [local contrast](studies/LAW-0366/gravity.md) with the same nuisance budget and growth data. Do not assign a dust abundance from gate probabilities.

The [anonymous relay](studies/LAW-0366/untag.md) is retrospective and depends on a singular host. One bulk point can invalidate it. Replace hard bipartition with an order-invariant rule that infers or rejects worldlines in a true bulk with no host labels. Freeze clutter rates, ties, missing receipts, proper intensity rivals and receiver dwell before scoring. Preserve the [independent ruler](studies/LAW-0366/meter.md). A fitted common clock or an unobserved background unit deserves an explicit cost.

Two additional precedents to carry forward are [Wittmer et al. on relaxation modulus versus equilibrium stress correlations](https://arxiv.org/abs/1508.03731) and [mobile-solute compliance and spontaneous buckling](https://www.sciencedirect.com/science/article/pii/S1359645422000830). The general softening, instability and step identity already have close analogues. A priority claim would require a much broader search. Focus the next test on a microscopic parameter fixed elsewhere and a signed observable that an ordinary loaded material cannot also match for free.

## Exploratory bridge for the next experiment

A useful exception to the linear ambiguity already appears with *nonlinear* loading. This post-archive handoff check is separate from the frozen scores. Use the N=L=4, m=1 canonical calibration in drive.py. With β=g=1 and a=0 or 47/80, take the zero-mean, unit-RMS pattern (3,−1,−1,−1)/√3. For total weighted load F the equilibrium stress slope at zero is B−Var(F)/4. Its next derivative is the third cumulant of F divided by four, by differentiating the Gibbs weights. The two slopes are both −869/15360. The curvatures are 23303/(768000√3) and 86971/(614400√3), respectively. A pattern mapped to its negative by translation would hide that contrast. Subtract the host's nonlinear stress independently. A free cubic host energy can spoof it.

Exact Python replay prints a, the slope, and √3 times the curvature. The enumeration uses the unnormalized integer pattern.

```python
from fractions import Fraction as F
from math import factorial,prod
from itertools import product
for a in [F(0),F(47,80)]:
    m=[F(0)]*4
    for k in product(range(5),repeat=4):
        if sum(k)!=4: continue
        w=F(24,256*prod(map(factorial,k)))
        y=sum(r*(F(1,1+x)+a*(x-1)) for r,x in zip([3,-1,-1,-1],k))
        for j in range(4): m[j]+=w*y**j
    assert m[:2]==[1,0]
    print(a,F(1,25)-m[2]/12,m[3]/12)
```
