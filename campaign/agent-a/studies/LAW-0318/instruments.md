# Operational tests, competing explanations and costs

## A common test across two matter models

The question is whether observations made before changing external charge predict the later energy. For the [rotor](reconstruction.md), translations commute with K. For binary matter they need not. The more general variational principle survives. At fixed diagonal energy, suppose the unknown coefficients multiply a prescribed list of operators. Matching the exact neutral expectation of each operator forces the two ground-state Rayleigh inequalities to saturate. A unique ground vector is then common. The coefficient difference must act as a scalar on that vector. Excluding such a direction establishes identification within the specified list. Additional operators, imperfect measurements and source backreaction are separate questions.

[Post-score protocol](echo-plan.md) · [Numerical inverse and phase readout](readout.py) · [Host data](readout.dat) · [Results](readout.log). Fresh 32/32 accepted eight-anchor rest cuts, density 48, thickness 60, slab counts 526–644. The open chain at m=.25 has 70 configurations. Treat its seven hopping amplitudes as independent unknowns even though the generator used $1/(2a_i)$. The known electric diagonal already contains the lengths, so a solver given the reciprocal hopping rule could compute these amplitudes directly. Here the inverse uses only the seven neutral bond expectations and the diagonal, with uniform starting value .45. No charged observation enters fitting. Positive definiteness of the neutral response is tested numerically through the spectral sum
$$J_{ij}=2\sum_{n>0}\frac{\langle0|T_i|n\rangle\langle n|T_j|0\rangle}{E_n-E_0},$$
where $T_i$ includes both hop directions. Mean smallest eigenvalue .24462 ± .00493. The mean energy of a four-link external pair above vacuum is 1.49265 ± .01489. The largest prediction error was below 1e−9 for full inputs and .001051 when expectations were rounded to .001. This is a noiseless synthetic fit plus a rounding experiment, with no shot noise or calibration drift. Adding a source-only scalar to the Hamiltonian passes all neutral checks and shifts that energy by the scalar. A charged measurement is necessary to test the common-law premise.

## Reading a length ratio without knowing the exposure

In the same controlled return experiment let $C_F(\tau)=\langle e^{iH_0\tau/\hbar}e^{-iH_F\tau/\hbar}\rangle$. Keep the state and all matter terms fixed. The voltage-like linear term in the initial phase changes sign when the insertion reverses. Then
$$-\hbar\,\partial_\tau[\arg C_F+\arg C_{-F}]_{\tau=0}=g^2\sum_i a_i F_i^2.$$
This follows by differentiating the two evolutions at zero and applying the quadratic identity [Bridge.echo_sum](Bridge.lean). No assumption about the initial distribution of electric flux is needed. It is important to use the same state for both signs. A quartic term, unequal couplings or delay mismatch generally changes this result. For the neutral ground state, the small-delay phase is odd, so the ratio of two sums measured at a common short delay approaches the ratio of the two costs with quadratic error. A coherent reference phase and a known unit segment are material inputs. Units of action cancel from the ratio. The argument does not derive Planck's constant.

| Supplied mass | Worst relative error at .2 | .1 | .05 | .025 | RMS error vs hidden lengths at .025 |
|---|---:|---:|---:|---:|---:|
| .25 | .000972 | .000242 | .0000604 | .0000151 | .10489 ± .00990 |
| .70 | .000667 | .000168 | .0000419 | .0000105 | .10489 ± .00990 |

Maxima over hosts and separations one to four have no standard-error interpretation. RMS is a per-host value averaged over hosts. At delay 4 the largest relative errors exceed one because the finite evolution and principal phases do not supply the derivative. Doubling the reference exposure nearly halves the short-delay ratio. The instrument reads the electric costs extremely accurately. Their interpretation as physical lengths still depends on a common calibration. The target for a simulator would be the same opposite-sign sum measured at two masses and several delays, with a test of the $g^2$ scaling and an independent check for source-dependent work.

## Count duration and overlap length

[Inputs and evaluator](records.py) · [All counts](past.dat) · [Uncertainty and boosts](records.log). Use only events received in the two completed past diamonds. No final size of the surrounding order enters. T is $\sqrt{2N_A/\rho}$ and L is $\sqrt{(N_A+N_B)/\rho}-\sqrt{2N_{AB}/\rho}$. The aligned endpoint protocol, event density and Poisson law come from a background generator. The midpoint separation and duration targets are 2 and 4. The first gap Δ at R=5, m=1 is supplied by the rotor calculation. The reported number of windows per period is $2\pi/(\Delta T)$ in units $\hbar=1$. It is a conversion, not an observed oscillation. For the ruler, hold the R=5 overlap matrix fixed and vary R=2.5 L in the three-state bound. This is a calibration sensitivity, not a fresh ground state for each inferred R.

| Density | Individual counts | Overlap | T | L | Windows per period | Inferred three-state U |
|---:|---:|---:|---:|---:|---:|---:|
| 8 | 39–90 | 5–28 | 3.9728 ± .0146 | 2.0203 ± .0114 | 1.0602 ± .0039 | 1.5195 ± .0041 |
| 32 | 205–305 | 42–87 | 3.9856 ± .0081 | 1.9987 ± .0060 | 1.0542 ± .0022 | 1.5160 ± .0022 |
| 128 | 912–1173 | 204–302 | 4.0009 ± .0037 | 1.9957 ± .0032 | 1.0493 ± .0010 | 1.5162 ± .0012 |

Rest means ± one SE over 256 independent hosts in each of nine density and boost cells. Ranges include all three boosts. The direct readings satisfy the 5% criterion. Maximum boost contrasts 2.05, 1.39 and 2.04 SE. The paired transformations preserve the rank arrays and counts. Half-weight common records give rest L of 2.592, 2.584 and 2.587. The previous capacity ruler is retired. Its factor per point varied with region size, so subtracting the smaller overlap region did not cancel the calibration. No general asymptotic rate is inferred.

Order clocks and calibrated length records succeed separately in this supplied ensemble. The charge dynamics still use Hamiltonian time. Multiplying every energy by c and dividing time by c preserves all evolution phases. A background metric producing identical full records is allowed. No observable in these tests distinguishes it from the record-based interpretation.

## Which information can a join erase?

For two bare routes P,Q with identical endpoints, $C=P-Q$ has zero divergence. A gradient gives the same endpoint phase along either route. An edge electric rotation $\exp(i\theta E_e)$ commutes with Gauss and changes the relative phase by $\theta C_e$ through conjugation of the shift. Thus physically controllable loop phases are possible. A gauge change of the entire apparatus cannot produce a fringe. With a pure square-summable field, distinct integer shifts are linearly independent. In Fourier space a nonzero trigonometric polynomial cannot vanish on a set of positive measure. Preserving every superposition or the full Gram matrix therefore needs as many dimensions as distinct shifts. One selected fringe requires less information. This conclusion does not require permanent classical records.

For a field-blind readout of two **unconditional** translations put $V=|\langle T_C\rangle|$, $L=C^TwC>0$, $K_f=\sum_e w_e\mathrm{Var}(E_e)/2$ and $A=C^TwE/L$. Since $[A,T_C]=T_C$, subtract their means in the two commutator terms and apply Cauchy–Schwarz to get $V\le2\sqrt{\mathrm{Var}(A)(1-V^2)}$. Also $L\mathrm{Var}(A)\le2K_f$. Hence
$$V^2\le\frac{8K_f}{L+8K_f}.$$
This is an analytical angle–momentum uncertainty bound, with the final inequality [checked in Lean](Gram.lean). The difference in electric work for the two routes changes by L under the cycle shift. If that difference is fixed on the whole supported input, the overlap with the shifted support is zero. Neither claim applies to a conditional inverse shift paying work. A flux-controlled switch can consume one of two equal-energy strings and store the same energy in matter, keeping an orthogonal arm label until recombination. This is an allowed rival, not energy generation.

The two four-amplitude states $(1,1,1,-1)/2$ and $(1,1,-1,-1)/2$ along an integer cycle orbit have identical flux distributions and one-winding overlap 1/4. Their two-winding overlaps are 0 and −1/2, yielding bright probabilities 1/2 and 1/4. [Exact checks](rivals.py). A second winding can therefore distinguish states that every diagonal electric reading and the first fringe fail to distinguish.
