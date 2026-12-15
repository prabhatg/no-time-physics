# Two mobile charges and the fine photon

[Study](../README.md) · [Protocol](../protocol.md) · [Extension](extend.md) · [Window](window.md) · [Scores](scores.csv) · [Diagnostics](score.log) · [Separate wave projections](splits.log) · [Theory](../threshold.md)

## One interacting action

Let φ be a pair of charge-one complex scalars on a periodic $L^3T$ lattice with spacing one. Distinct flavor protects the exchange channel against annihilation. This doubles the sea relative to [LAW-0186](../../LAW-0186/cells/README.md). On the half grid let U transport from head to tail. Put a charged two-flavor auxiliary χ at every nonempty face center f including four-cells. With k active directions, $w_k=6h\,2^k/81$, $h=.25$, $m=.1$,

$$
 S=\beta\sum_\square(1-\mathrm{Re}\,U_\square)+m^2\sum_v\|\phi_v\|^2+
 \sum_f w_k\,\mathrm{mean}_{v,\gamma}\|\chi_f-U_\gamma\phi_v\|^2 .
$$

The mean runs over all $2^k$ corners and k! shortest routes apiece. Completing the square, the center conditional has mean $F_f=\mathrm{mean}(U_\gamma\phi_v)$ and complex variance $1/w_k$ per flavor. With measure $w_k\,d^2\chi/\pi$ and $d^2\phi/\pi$ per component the scalar matrix is $H=dI-A^\dagger A$, $(A\phi)_f=\sqrt{w_k}F_f$, $d=m^2+6h(80/81)$. Jensen and the incidence multiplicity give $H\ge m^2I$. The gauge weight includes $(\det H)^{-2}$.

Choose a coarse axis. Every normal corner path lies in one closed half slab and each fine plaquette does too. Fix all spatial variables on the exterior slices and spatial links and centers on the midpoint. Divide the exterior slice actions between neighboring slabs and split the midpoint action equally. Integrate normal links in each half independently. Reflection reverses the links and interchanges the two factors. Thus the full transfer between X and Y is $\int B(X,Z)\overline{B(Y,Z)}\,dZ$, positive on the enlarged states and after the same Haar projection on both sides. Gaussian convergence follows from the mass and completed squares. The argument includes both flavors at either β. It gives no automatic positive spectral theorem for an arbitrary line completion joining two slices. The [old direct gauging](../../LAW-0186/improved/README.md) still fails.

## Sampling and reproduction

[box.h](box.h) forms F by averaging the $2k$ incoming transports from level k−1. Each route acquires $1/(2^k k!)$. Sample all centers, then propagate weighted centers back down the adjoint recursion into suffix sums W. The corner conditional has mean $W_0/d$ and variance $1/d$. Update links from level 1 up to 4. No route uses two edges of the same level. At an edge the new lower prefix and unchanged upper suffix therefore give the exact conditional exponent $\mathrm{Re}\,\bar s U$ where s is β times the Wilson staple plus the oriented flavor product of prefix and suffix divided by k. The factor two from the cross term cancels the two in $2k$. Alternate symmetric Metropolis shifts with the reflection $U\mapsto s^2\bar U/|s|^2$ at nonzero staple. This involution preserves Haar measure and the exponent. Discard χ before proposing a uniform ±1 space-time flux insertion with a compensating seam and the marginal φ,U action every fourth sweep. Resample χ on the next sweep. These conditional kernels preserve the target. Their ordered composition need not be reversible.

[validate.cpp](validate.cpp) compares the independently assembled matrix to the recursive action, 100 link conditionals to action differences, the flux increment and inverse, and the free constant mode. Random site rephasings on the first field per measurement stream change no entry by $10^{-7}$ or more. Free matter agrees with a [spectral calculation](../pairs/match.txt) to that tolerance. All solves recheck squared residual below $10^{-18}$.

| β | L,T | Fields per ordered or random start |
|---|---|---:|
| 2 and 4 | 4,12 | 192 |
| 2 and 4 | 6,12 | 128 |
| 2 and 4 | 8,12 | 80 |
| 2 only | 4,32 | 128 |
| 2 only | 6,18 | 96 |

Discard 160 sweeps then record every fourth. The 2,048 fields have only six accepted recorded flux moves. There were 45 changes of rounded plane averages between records, which can also be induced by local moves or rounding. At β=4 L=8 T=12 the plaquette means differ by .00154 with ordered and random starts. The scalar quadratic action near one per flavor and site checks the Gaussian condition only. Positive-pair truncation estimates of integrated autocorrelation reach 13.819 saved intervals for the plaquette. Read the separate channel estimates and block sensitivity in [score.log](score.log). Do not pool or interpret statistical errors as covering sector trapping.

## Observations

At a random source solve two columns of $G=H^{-1}$ at separation z. Use $O_0=\phi_1^*\phi_2$ and $O_1=\phi_1^*(x)U_z\phi_2(x+z)+\phi_1^*(x+z)U_z^*\phi_2(x)$. Shift the entire sink, giving true total momentum. Wick contraction gives $|G|^2$ in 00. Average the two off-diagonal entries, retaining the raw sum convention for the z string. For a diagnostic project onto the largest generalized eigenvalue at lags 2 and 1 if the reference matrix is positive and the eigenvalue lies in (0,1]. An excited or thermal mixture can pass that condition.

Construct compact spatial Coulomb dressing g on each slice. Initialize from a rooted tree, relax with three reflections per alignment step and stop at the sampled RMS divergence below $10^{-9}$ or 320 iterations. The largest sampled residual is about .000117. Use the unit phase of $\sum_x g_t(x)U_t(x)\bar g_{t+1}(x)$ to carry the remaining phase between slices. A zero sum would be singular. [Copies and net flux](../pairs/README.md) limit the interpretation. Compare a fixed temporal line closed by shortest segments in x,y,z order. Both are compensated on the torus. Even an additive rest shift a changes a squared-energy difference by $2a(E(p)-E(0))$.

On the same links use midpoint phased plaquette sines $F_{xy}$ and $(q_xF_{xz}+q_yF_{yz})/|q|$ for fine lattice momentum q, summing all temporal origins at even fine lags. The final shear column is a local quadratic proxy. Use signed xy stars including interchange. No polarization interpretation at zero momentum. For each positive triple take $\mathrm{acosh}[(C_{t-1}+C_{t+1})/(2C_t)]$, leaving invalid results missing. Evaluate $v=\sqrt{E(p)^2-E(0)^2}/|p|$ for matter and $E(p)/|p|$ for the putatively gapless photon. Neither operation proves isolation or gaplessness. Delete blocks of eight and recompute ratios jointly. Lag centers 2 and 3, 100 and 110, all 16 start/box/coupling cases give 64 tests. Of the five ratios P/A, P/B, D/A, D/B, P/D, respectively 32,35,32,35,64 have finite errors. **Zero** in each column have $|\hat r-1|+2s<.01$. Missing errors cannot pass. Absolute momentum is in coarse units. Undefined divisions in the CSV, including zero momentum, are retained. The .3 valence test uses both heavier lines on the first 32 T=12 histories with unchanged sea.

### Follow-up after scoring

[Separately project](shell.md) $X_p=w_{p,t}^\dagger G w_{p,0}$ using $w_p=\bar g\exp(ipx)/\sqrt{L^3}$. Products $\mathrm{Re}\,\bar X_p X_q$ cancel the residual phase and have nominal total momentum q−p. Root-dependent copies can affect this construction. Use 48 fields per start. Check the free temporal lines and the zero-wave inequality before scoring. The latter uses absolute tolerance $2\times10^{-9}$ after a $10^{-10}$ comparison failed on rounded free records. The analytical bound is unchanged.

At L=8 T=12 lag 2 the ordered β=2 rest energy falls from 3.205 local to 2.375 projected, and the apparent $2E_D-E_P$ moves from −.103 to +.290. At β=4 it falls from 2.409 to 1.541, with the difference moving from −.778 to −.017. Samples and operators both change. The free T=12 projection alone already reports +.05987 for an unbound pair. [Separating windings](../pairs/README.md) matters. Compare 110 and 220 in the [chart](../sharing.svg). Their total momenta differ. For an equal-total-momentum comparison the ordered β=2 L=4 110 value 1.2702(46) contrasts with L=8 220 at .9904(.010). The free minima also differ. No binding energy or continuum speed can be assigned from these numbers.

### Record formats

The [annex](../../../archives/LAW-0187-records.zip) has b2,b4 and s2,s4. Filenames are L−T−start with 0 ordered. Each obs row contains sweep, acceptance, plaquette, density, action per coarse site per flavor, proposed action difference, signed accepted axis or zero and six averaged fluxes. Each corr or heavy row has index, residual and diagonal G, then rays 000,100,110,200,220, lags 0 through T/2 and eight real values 00,01,11,D,fixed,A,B,shear. Each shell row starts with index (−1 free), followed per lag by projected 000,100,110,200,220, dressed 000,100,110 and split 110 using −100 and 010. Raw gauge fields are regenerated by [replay](replay.sh) with the full option and verified by hashes.
