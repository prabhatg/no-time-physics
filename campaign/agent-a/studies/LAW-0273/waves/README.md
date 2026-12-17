# Which waves can feed the first shell?

**A Fourier dispersion alone leaves a bottleneck.** The two parent boxes still exclude pairs within .001 m if we retain only the inner momentum cube. A wider momentum band restores near-resonant access. Exact elastic collisions can feed the first shell, but only from a special set of shells. This restriction disappears for some detunings far below the resolution of the parent records.

[Design](design.md) · [Scan](scans.py) and [log](scans.log) · [Count test](bridge.py) and [log](bridge.log) · [Phase test](phases.py) and [log](phases.log) · [Z3](algebra.py) and [log](algebra.log)

Use the [LAW-0272 test](../../LAW-0272/long/README.md) with a changed spatial operator. Set the radial rest mass to unity and write L for m times the box length, c=2π/L and p=(1,0,0). Angular and radial linear frequencies are c|j| and √(1+c²|j|²) respectively. Momentum indices are integers and collisions add them without wrapping. We use continuous time and an ideal truncated Fourier system. A nonlinear FFT solver would need exact convolution or adequate padding for the degree of each nonlinearity. The K=floor(N/3) cube is the inherited UV diagnostic. It is not a promise of alias-free nonlinear evolution.

## First-shell triads and quartets

For outgoing angular p,q with all index components bounded in magnitude by K, the invariant satisfies

    s = 2 c² (|q|−qₓ) ≤ 2 c² (√3+1) K.

An incoming radial pair at that momentum needs invariant ≥4. Allow an absolute frequency error W=.001. Even increasing the outgoing energy by W raises the upper bound only by 2W c(1+√3 K)+W². Arb bounds it by 3.805 on the 56³ box with L=32 and 3.509 on the 64³ box with L=36. The zero-width necessary caps are 19 and 25, with no guarantee at these minima. This is an independent check of the phase-space loss in the parent calculation.

| L | K | Triad absolute gap | Example pair absolute gap |
|---|---:|---:|---:|
| 32 | 18 | .00001586 | Excluded within .001 |
| 32 | 27 | .00000224 | .00000352 |
| 32 | 37 | .00000149 | .00000207 |
| 36 | 21 | .00005334 | Excluded within .001 |
| 36 | 31 | .00000122 | .00000364 |
| 36 | 42 | .00000122 | .000000628 |

The three caps per volume give the parent inner cube, the full non-Nyquist cube and the inner cube at doubled resolution. For example at L=36, K=42, incoming radial indices (−5,21,18) and (−5,20,20) give p and (−11,41,38). Peak searches use floating point. Arb checks the selected signed gaps and retunings. Triads run over every q modulo transverse permutations and signs. Pairs use only incoming legs differing by at most two in each index. The logs count representatives within .001, .0001 and 2π/20000 in that order. They are accessibility tests, with no occupation, linewidth or matrix-element weighting.

**Exact resonance and near resonance differ.** Let X=(L/2π)² and E=1+|q|. Decay from radial index j would force X=E²−|j|². A radial pair with squared indices a,b would require X=[(E²+a−b)/(2E)]²−a. Both right sides are algebraic. For nonzero rational L the left side is transcendental by the transcendence of π. An exact linear resonance of these types is therefore impossible in this ideal box. At the large K=42 example reducing L by 1.58846 ppm would give exact resonance. This arithmetic result is fragile to altered boundaries, medium effects and finite duration.

## A discrete obstruction to continuum elastic transport

The elastic event (0,2,0)+(0,0,2)→p+(−1,2,2) has lengths 2+2=1+3 and exactly conserved momentum. Invariants s,t,u in mass units are c² times (8,−4,−4). The [inherited tree amplitude](../../LAW-0272/elastic/README.md) in m²/f² units is .178758 and .104990 for the two volumes. On the old grids even this low-lying event has leapfrog detunings −.000471 and −.000322 respectively.

There is a selection rule for **every** exactly resonant angular quartet of nonzero modes. If a leg has integer norm k then write energy conservation as √A+√B=k+√Q with A,B,Q positive integers. Set d=(A+B−k²−Q)/2. Squaring gives √(AB)=k√Q−d. Thus 2kd√Q=k²Q+d²−AB. If d is nonzero, √Q is rational and hence integral. The rational sum of √A and √B then gives rational roots individually by taking the difference of squares. If d vanishes, A+B=k²+Q and AB=k²Q, so the multisets of norms agree. Z3 checks the polynomial reductions. In either branch **the count in all integer-norm shells is conserved** by exactly resonant angular 2↔2 transport.

An exploratory stress uses the copied [640](fine640.dat) and [4800](fine4800.dat) records from LAW-0272. Keep each angular energy fraction, replace each nonzero mode's frequency by c times its index norm and use N=48, L=32 at both times. Ignore angular zero as in the parent. For an integer index norm j below J≤16, the original chord magnitude divided by the first chord lies between sin(πj/48)/sin(π/48) and j. This follows from decreasing sin(x)/x on the component intervals. Allow a ratio tolerance .00002, exceeding printed rounding and shell grouping for these low modes. For each energy bin assign its entire weight to the smallest compatible j or, if none, to J. Dividing by c times this index overestimates the possible integer-shell count, including bins belonging entirely to irrational norms. The unknown allocation inside a bin cannot raise this bound.

At J=16 Arb gives **initial count ≤.260054**, whereas the final first shell alone carries ≥.670597, in the parent count normalization. The implied net feed from outside exact angular resonances exceeds .41054. At J=8 the lower bound still exceeds .245. This is a conditional inconsistency of mapping those records to a closed resonant transport model. The records came from a different dispersion, and the remapping does not predict a new field trajectory. The continuum kinematic witness remains intact.

## What to measure

A near-resonant counterexample using the populous √2 shell is

    (0,1,1) + (−4,−6,4) → (1,0,0) + (−5,−5,5).

At L=32 the frequency mismatch Δ=c(√2+√68−1−√75) is .00003353174. Over T=4160 the phase rotates by only .13949 radians. The free rectangular-window coherence |sinc(ΔT/2)| is .99919. An exact-resonance filter would discard this quartet.

Record phase-resolved amplitudes in the interaction picture and form Z=exp(−iΔt) p* q* r s, using p,q for outgoing amplitudes and r,s for incoming. For the single-quartet Hamiltonian g(Z+Z*) the instantaneous first-mode gain is 2g Im Z. Integrate this signed current, check equal gain on q and equal losses on r,s, and include the interaction energy. Test opposite relative phases with all four amplitudes initially unit modulus, s=±i and the others 1. Both have zero interaction energy initially. If x is the gain on p, the physical energy identity is 2g Re Z=Δx and

    (dx/dt)² = 4g²(1−x²)²−Δ²x².

Two numerical implementations integrate the complex amplitudes and the differentiated real equation, agreeing to 10⁻⁹ in gain. An initial lower-precision solve failed the comparison near the separatrix, so the replay uses smaller steps and tighter tolerances. Controls recover x=±tanh(2gT) at resonance and zero gain at g=0. At trial g=.0001 the detuned gains at T are ±.679059. At .001 the sign has already reversed by the endpoint. The unit-occupation normalization here differs from the stored field densities. These trials illustrate identifiability, with no calibration of g to the real field.

For a field test isolate momentum-conserving contributions from the exact nonlinear force, preserve their phases, and compare forward and time-reversed work. Effective elastic exchange graphs and explicit radial mediation must not be counted twice. Supplied mass, box geometry, phase convention and duration remain necessary. A fundamental metric with these records survives.

For offline reproduction run bash replay.sh with the study's Python dependencies. The bridged count, near-elastic search and coherent trials are exploratory additions to the frozen scan.
