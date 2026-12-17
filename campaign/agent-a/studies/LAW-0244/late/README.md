# Can the QCD crossover or nucleosynthesis rescue a missing cold abundance?

[Design](plan.md) · [Inputs](inputs.csv) · [Calculation](late.py) · [Results](late.log) · [Lean](Late.lean) · [Parent](../../LAW-0243/thermal/README.md)

**For the homogeneous Jordan model a thermal fluid obeying the bounds below can change the comoving amplitude from 400 MeV onward by at most 0.1812% of the full cold target at 5.43 meV, or 0.0492% at 20 meV.** This includes arbitrarily rapid changes in the sound speed within the specified bounds. It cannot supply the missing 20 meV amplitude from the parent result if the amplitude at 400 MeV is still at that level. The evolution from 140 GeV to 1 GeV remains an important gap. I received the previous equations and late-production question and derived the following control independently of the electroweak integrator.

## A nonlinear bound with no oscillatory integration

Use the parent flat expanding Jordan solution with x=mt, h=H/m, C=3M²m², r=ρ/C, F=(ρ−3P_fluid)/C, Y=Φ−1, p=Y−F, V=Y′. A prime differentiates x. Set N=ln a, a initially one. The homogeneous equations and constraint are

    p′=V−F′,  V′=−p−3hV,  h′=(p+F)/2−2h²,
    (1+Y)h²+hV=r+Y²/4,   r_N=F−4r.

Assume the matter fluid is separately conserved with 0≤F≤r, and F absolutely continuous with |F_N|≤−2r_N. Equilibrium matter with pressure between zero and ρ/3 and 0≤dP_fluid/dρ≤1 suffices. A mixture out of equilibrium needs the bound along the actual history. The bounds exclude discontinuous trace jumps, vacuum domination, independent coherent sources and arbitrarily fast variations in pressure at fixed density. For example at r=1, P_fluid/C=.25, taking F_N=10 exceeds the limit 7.5 despite an allowed instantaneous pressure. A short interval with that slope and conserved r is locally possible outside this class.

Let S=√r_initial ≤10⁻⁵, L=√(p²+V²), and introduce

    E=L²+3hpV−p³/2−3Fp²/4,    R=√E,    Q=a^(3/2) R.

On the small branch L_initial≤.001, Q_initial≤.009 S, the result is

    |Q(N)−Q_initial| ≤ 4.5 S².

**Derivation.** The h′ term would leave a secular absolute-value estimate if treated independently. The cubic terms cancel it to first order in Y. [Lean](Late.log) verifies the exact identity

    E′+3hE=−(2p+3hV−3p²/4−3Fp/2)F′−6h²pV−3hp³/2−9hFp²/4.

Start on a continuation interval with L≤.001 and Q≤.01 S. Write u=S exp(−3N/2). Conservation gives r≤u² and F≤u². The positive constraint root obeys h≤2(u+L) by substituting this trial value with V≥−L, Φ≥.999 and |Y|≤L+F. Initially this gives h≤.00202. Even this loose bound and 2|pV|≤L² give .99 L²≤E≤1.01 L². Thus L≤.02u and h≤2.04u<.001. This also establishes the sharper comparison at the initial point. The F′ coefficient in absolute value is ≤2.2 R, and the remaining terms have magnitude ≤2h E (3h+3L+3F). Therefore

    |Q_N| ≤ 1.1 a^(3/2) |F_N| + 7u Q.

The norm is locally Lipschitz on this branch, including at the origin where the inequality holds almost everywhere by continuity of the positive quadratic form defining the norm. Integration by parts gives

    ∫ a^(3/2)|F_N| dN ≤ 2[r_initial − a^(3/2) r + (3/2)∫ a^(3/2)r dN] ≤ 4S².

The other term integrates to ≤7 S²/150. The total is below 4.5 S², which improves Q≤.01 S strictly. The L bound also improves strictly, closing the continuation argument. This estimate is phase independent. It needs neither a numerical time step spanning all oscillations nor an assumed cancellation at a transition.

## Converting to a reference signal

Use the same leading cold projection as the parent when the forced component has died away. In that limit h,Y,F tend to zero and C Q²/4 measures the comoving oscillation energy. During forcing Q is a modified amplitude including motion of the minimum. No instantaneous particle number is assumed. With the parent's conserved effective entropy and 3.91 convention, define Q★ by C Q★²/4=(ρ_cold,today/s_today) s_initial. This uses the parent 0.1200 physical density parameter and yield .4374643 eV. The drift in units of this reference is ε=4.5 S²/Q★. If Q_initial=Q★ the maximum fractional change in its square is ε(2+ε). If initial amplitude vanishes the fraction is at most ε².

| Starting temperature | ε at 5.43157 meV | ε at 20 meV |
|---|---:|---:|
| 1 GeV | .01962 | .005328 |
| 400 MeV | .0018113 | .0004919 |
| 250 MeV | .0005153 | .0001400 |
| 155 MeV | .0001206 | .00003274 |
| 5 MeV | 1.352×10⁻⁸ | 3.672×10⁻⁹ |

Entries are numerical evaluations of the bound, rounded. These are nested intervals and should never be added. At 400 MeV all four test masses pass the 1% criterion. For 5.43 meV the bound on the change in the matched square is .363% from 400 MeV. At 5 MeV a matched amplitude gives a cold-to-fluid ratio 1.17×10⁻⁷. The instantaneous Jordan expansion can oscillate more strongly than this density ratio suggests. At that anchor Q★/S=.0006831 and L≤Q★/√.99, so |Y|/S, |V|/S≤.0007 and |Y|≤10⁻¹². Substituting H/H_fluid=.99964 and 1.00036 in the constraint brackets its positive root, with H_fluid=m√r. This is an expansion check at one temperature. A light-element reaction calculation is still needed for an observational BBN limit.

The energy and entropy degrees of freedom at T≥155 MeV use [Saikawa and Shirai, Appendix C, Table 1](https://arxiv.org/pdf/1803.01038#page=48), equations C.1–2, with coefficients transcribed in inputs.csv. At 5 MeV use ideal photons, electrons, positrons and three thermal neutrino species giving 10.75. These are reference scales. The proof does not require differentiating a fitted QCD curve. No lattice covariance or empirical uncertainty is implied.

## Entropy and limits

[Neutrino decoupling, Eqs. 5.4–5.6 and Table I](https://arxiv.org/pdf/2511.04747#page=13) gives effective h_today=3.9301 in the Section 3 oscillation case. This quantity tracks the scale factor, distinct from defining kinetic entropy when neutrinos depart equilibrium. It increases the baseline abundance by .5141% at fixed early state. A separate increase D≥1 in comoving bath entropy at fixed final temperature would divide the cold abundance by D. Taking the old early projections literally, the 3.828 and 4.366 meV cases would require D=4.30 and 2.49. At 20 meV the required .000393 is impossible for dilution. These factors ignore extra trace production and changes to expansion from any actual entropy source. They do not establish the viability of such a source.

Six Lean results check algebra, fluid and bootstrap implications. Eight Z3 exclusions and a satisfiable rival test coefficient envelopes, the expansion bracket, dilution and the rate premise. Continuation and integration are analytical. Two independent numerical step caps in a short direct Jordan evolution check a radiation null, moving trace and signed interference controls. They do not simulate all of BBN. Run `bash replay.sh` or `bash replay.sh --skip-lean` in the parent environment. Thermal and nuclear times use supplied metric dynamics. Scale factors and temperatures rely on background calibration. A same-record fundamental metric survives.
