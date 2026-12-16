# A common sharp edge can close the scale gap

**Certified (Arb), conditional on H1 and H2 throughout.** H1 takes the event intensity to be the positive moment ρ = ∫ t dS. H2 sets k_c = .0652038379215 ρ^(1/4) in tower units. A 39-group tower with one common edge and one new mass misses k_g by just −0.04659%. One additional group with a split mass permits **exact** equality by continuity. A 91-group example restores the historical unfiltered charge coefficient as well. These are tuned counterexamples to a matter-independent obstruction. They change the spectrum and soft charge budget of the fixed-spectrum theorem. None produces the Planck momentum M_P itself.

The local forecasts are in plan.md, split-plan.md, magnetic-plan.md and order-plan.md, each with a digest. The latter three extend the preceding search after seeing its results. Run `bash replay.sh` with Python, python-flint, sympy, scipy and z3-solver. It checks all four digests and regenerates the CSV and all six logs. Numerical CSV columns are rounded. Its sign decisions and the interval logs use Arb at 600 bits. The continuity arguments here are analytical, outside Lean.

## Common conventions and inverse fit

Use the LAW-0212 visible proxies in scan.py, three leptons and six quarks with three colors. Every Dirac has two neutral complex scalar partners at its mass. Replace all old high groups. With t invariant squared mass, a = 4m² and β = √(1−a/t), a single row contributes

- shear dS = (j β³ + h β⁵) dt
- soft charge q²(c β + d β³) dt/t

on [a,top] to both channels. D means one Dirac, S three complex scalars, G one Dirac plus two complex scalars. Added particles have the same charge magnitude in each group unless specified.

| Group | c | d | j | h |
|---|---:|---:|---:|---:|
| D | 2 | −2/3 | 1/6 | −1/15 |
| S | 0 | 1 | 0 | 1/10 |
| G | 2 | 0 | 1/6 | 0 |
| Visible | 2 | −2/3 | 1/6 | 0 |

Add photon shear P dt on [0,1], P=1/3. Set B=8 ln(2)/3, M_P²=B/(2π), L=B−P and charge target (1−η)4π×137.036. A direct Maxwell term −ηF²/4 supplies η=.01 at fixed soft normalization. It clears the unit-charge spinless πα/4 floor and the earlier transverse bound. This is a necessary check only. η=0 is the unstable comparison. Absolute masses use the input 1.22089×10¹⁹ GeV for M_P. Neither durations nor lengths follow from these calibrations. A fundamental metric remains allowed.

Write Q=k² and J(Q)=∫ dS/(t+Q). The paired gap in the CSV and endpoint searches is 4Q[J(Q)−J(4Q)]/B−.05 at k_c. Its integrand before normalization, 12Q²/[(t+Q)(t+4Q)], increases strictly for t>0, so the unique zero defines k_g. The 1% test always uses |k_c/k_g−1|. The other wave is Xg(Q)=1−QJ(Q)/B. The J primitive follows by substituting β and reducing successive odd powers using β²=1−a/t. verify.py checks the two moments and charge by symbolic differentiation and independently integrates the 91-group example numerically.

Assign yL shear to visible rows by increasing their common top U. For k identical new groups of charge q the required residual charge divided by kq² determines H=atanh(v), v=β(top), by
2[(c+d)(H−v)−d v³/3]. Its derivative 2(cv²+dv⁴) is positive. Set V=(1−y)L/[k(j f3+h f5)] with f3=v³−3(1−v²)(H−v), f5=v⁵−5(1−v²)(H−v−v³/3). Then a=V(1−v²). Signs bracket both inversions. The charge deficit stays positive between adjacent samples by monotonicity, giving a continuous path. Of 23,760 samples across k=5…24, q=1 or 2/3 (codes 1,2), two η and three spin choices, 536 adjacent intervals bracket equality. Each charge and η has 50 G and 42 each D and S intervals. This includes light, vacuum-unbalanced and unstable controls.

## Species scaling under H1/H2

**Certified (Arb)** in sweep.log. N=21+k counts G groups, proportional to the number of matter fields. Panel 0 sets y=21/N. Panel 1 instead fixes V=U and solves the charge equation at each U before bracketing total shear. Both sampled ladders pass 1% for k=17,18,19,256 only. At k=18 panel 1 gives M₁≈8.06525×10¹³ GeV and (k_c,k_g)/M_P≈(.0920161960,.0920590856).

| Starting N | Equal stress log₂ doubling ratio for k_c | k_g | Common top k_c | k_g |
|---:|---:|---:|---:|---:|
| 32 | −.1192 | −.4665 | −.1192 | −.4665 |
| 64 | −.0664 | −.0448 | −.0666 | −.0472 |
| 128 | −.0099 | +.1984 | −.0126 | +.1859 |

The −1/2 law fails along these charge-refitted paths where thresholds move. In an ideal massless shear control U=6L/N, ρ=P/2+3L²/N. At Q=x/N the paired integral from matter is (4x/6) ln[4(6L+x)/(6L+4x)], independent of N. The photon contributes 4PQ ln[4(1+Q)/(1+4Q)] tending to zero. Strict increase around the unique limiting root gives k_g proportional asymptotically to N^(−1/2), while H1/H2 gives a positive floor for k_c. The massless control has divergent charge and does not test a fixed light-species theory with finite charge.

## Split masses and removal tests

**Certified (Arb) under H1/H2.** Hold 18 new unit G at M₁ and add n at M₂. For n=52 one heavy G has neutral scalar partners. The common edge U fixes H₁ by charge at each trial heavy rapidity H₂. The H₂ intervals [.01,6] and [1.9,2] respectively give opposite paired signs. The initial n=52 [.01,1.5] endpoint test failed, prompting an exploratory extension through 4.7. A preliminary 4.8 solver failure gives no exclusion.

Shear brackets U in [.2,.3] and [.1,.2] respectively. For fixed H₂, |dH₁/d ln U| ≤16/(72v₁²)<.23 by the visible charge bound. H₁>8 by the largest U,H₂ endpoint, giving .99<f3<1 and 0<f3′=6v(1−v²)(H−v)<.00003. Thus the light shear increases with U. Bounding its f3 by [.99,1] and heavy f3 by endpoint values preserves the outer stress signs throughout. The unique U is continuous and the much tighter boxes in bounds.py check both U faces over each final H₂ bracket. Rounding follows the interval logs.

| n | U | M₁, M₂ GeV | common k/M_P | ρ/M_P⁴ | Xg(4) |
|---:|---:|---|---:|---:|---:|
| 1 | .2279839194 | 8.72023×10¹³, 7.52739×10¹⁷ | .09177663866 | 3.92496649 | .04191972 |
| 52 | .1262807617 | 8.29285×10¹⁴, 1.16457×10¹⁸ | .08681845775 | 3.14308141 | .03331956 |

Both fail the historical .1255112985611 wave at 1%. Halving H1 reduces k_c by 15.91%. Adding the high states passes a 10 TeV mass screen only. bounds.py checks their leading muon polarization and heavy box estimates using LAW-0208/budget.md and LAW-0212/loop. This gives no detector, lifetime or relic inference.

**Certified (Arb), H1 and alternate H2.** Taking C=.15678529349682 increases k_c/k_g at both solutions by 140.454%. order.py keeps the 91 groups but puts the 52 at a=1 with V=cosh²H₂. Solve charge for H₁ and stress for H₂ at each U. On [.0001,.001]×[.8,1] H₁>11 and |dH₁/dH₂|<3. The rising heavy stress dominates the light correction since (52/6)V f3′>1 there and 3U×3×.00003<10⁻⁶. The face signs bracket a unique continuous H₂. Opposite paired signs give a separate exact match near U=.000732439005, V=1.971287888, M₁=3.13534×10¹² GeV, ρ/M_P⁴=30.7209734, k/M_P=.3691170161. The historical wave again fails at Xg(4)≈.25707 (numerical endpoint estimate).

## Vacuum and color costs

**Certified (Z3) count checks** in verify.py. With p fully charged new G and n neutral-partner G, the unfiltered high-energy coefficient in the old units is (16+3p+2n)/3. All charged fails 75. One neutral pair forces p=69. This count does not restore a complete magnetic sector. Two equal-mass complex scalars cancel one Dirac free flat determinant under identical regulation. This leaves positive stress fluctuations. If ρ is literally vacuum energy, the table implies Λ/M_P²=8πρ/M_P⁴ without subtraction in the unreduced convention, incompatible with attributing this density to the cancelled free term. A photon contribution, interactions and the vacuum counterterm still need independent treatment.

With six quarks and all extra fields colorless the one-loop coefficient b in 16π² dg/d ln μ=b g³ is −7. Making the visible neutral partners twelve triplets gives −5. Promoting each added G, D or S to triplets adds 1, 2/3 or 1/2 respectively per group. All-triplet G additions at the closures lose asymptotic freedom and require refitting both spectral budgets. These alternatives leave confinement and nuclear scales undetermined.
