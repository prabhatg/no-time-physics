# A two-source consistency test with no fitted scalar charges

**CONDITIONAL physical law.** A single light scalar sets the dark-energy dynamics and the local mass changes, with canonical χ normalization as in [LAW-0163](../LAW-0163/dynamics.md). Use the same homogeneous motion in the laboratory and cosmos, unscreened long range, fixed measurement epoch, matched geometry, negligible gravitational self-energy and no other differential forces. Write $v=\dot\chi/H_0$, $K=v^2=3\Omega_\chi(1+w_\chi)/2$, $b_i=\partial_\chi\ln m_i$, $u_i=vb_i$. This w is the field's equation of state, not an effective fit ignoring energy exchange. For clarity Y and C here are the laboratory logarithmic rates per year, not divided by H₀. Let $a=\dot{\ln\alpha}/H_0$, $h=v(d_h-d_g)$, $\delta=v(d_\delta-d_g)$, $l=v(d_l-d_g)$.

**VERIFIED within the response model.** [Charge derivation](force/README.md) gives
$$
u_i=vd_g+Q_h^i h+Q_\delta^i\delta+Q_l^i l+Q_e^i a,\quad
\eta_s^{ij}[K+u_s(u_i+u_j)/2]=u_s(u_i-u_j).
$$
For known direction $b_i=B_i d_e$ this eliminates the overall slope and speed. With $B_i=Q_e^i$ and a negligible mean-force correction it gives Agent B's $\eta_s(1+w)=2a^2Q_e^s\Delta Q_e/(3\Omega_\chi)$. For arbitrary slopes, clocks Y and C sample only $-6.95a$ and $-8.78a+0.046h-0.0017\delta-l+9a/13400$ in Hubble units. A common mass scaling is invisible. Even perfect dimensionless clock ratios and w cannot in general fix the Earth-sourced signal. A stationary field may still mediate free fall.

## Eliminate the common scaling

**VERIFIED algebra.** Compare test i minus j in two separately sourced measurements. Write
$$
R_s=\frac{2+\eta_s^{ij}}{2-\eta_s^{ij}}
=\frac{K+u_s u_i}{K+u_s u_j},\qquad t=u_i-u_j.
$$
A common normalization of gravity cancels. One source and three test bodies already give the consistency check $(R_s^{ij}-1)(u_l-u_j)=(R_s^{lj}-1)t$, without w, provided both relative mass drifts are independently known. The shared denominator requires the same reference j and source.

**VERIFIED arbitrary sources.** Put $G=u_j$, $A=u_s-u_j$, $B=u_r-u_j$, $P=t/(R_s-1)$ and $R=t/(R_r-1)$. Then $P=G+K/(G+A)$ and $R=G+K/(G+B)$. Let $D=P-R-A+B$, $N=RB-PA$. The [elimination](tests.py) yields
$$
DG=N,\qquad \boxed{K D^2=(P D-N)(N+A D)} .
$$
Thus only relative material drifts enter. Require nonzero ratios in the denominators, $v\ne0$ and D nonzero to infer K. For example $G=0,A=1,B=-1,K=1,t=1/4$ gives $D=N=0$ despite different source ratios. For a fixed direction of charges one can instead use a single source as above.

**VERIFIED matched special case.** Use source compositions identical to i and j in turn. The [independent derivation](force/README.md) and [Lean identities](Check.lean) give
$$
\boxed{K(R_i-2+1/R_j)^2=t^2(R_i/R_j-1)} .
$$
This follows by taking the determinant and the second difference of the matrix with entries $K+u_m u_n$ for m,n in {i,j}. In weak fields $K(\eta_i^{ij}-\eta_j^{ij})\simeq t^2$. The leading sign is nonnegative. This difference compares **two attractors**. The Earth-only bounds cannot be subtracted to obtain it. If $t=0$ the identity supplies no useful determination of K. With two orthogonal fields carrying charges (1,1) and (0,1) for the bodies and velocity (1,0), the two sides are 1/4 and 1/2. One moving component need not imply one force mediator.

## Select the α response by composition

**VERIFIED construction within the nuclear approximation.** For each nuclide j form the row $(1,Q_h,Q_\delta,Q_l,Q_e)$ from [Damour and Donoghue, Eqs. 73–76](https://arxiv.org/pdf/1007.2792) with $F_A=A/(m_A/{\rm u})$. Take the five rows below. Delete the last column, then let $w_j$ be the signed four-row minor deleting row j. Laplace expansion with a duplicate column proves $\sum w_j=\sum w_j Q_h^j=\sum w_j Q_\delta^j=\sum w_j Q_l^j=0$. Choose sign and scale so the positive and negative parts are mass fractions summing separately to one. The independent fifth column leaves $\kappa=\sum w_j Q_e^j\ne0$. This cancels even arbitrarily large non-electromagnetic slopes **in this linear model at the exact weights**. Evaluate instantaneous logarithmic derivatives at fixed constituent numbers. Extra binding, containers and supports have been omitted.

| Nuclide | [NIST mass in u](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=&ascii=html&isotype=some) | Composite i | Composite j |
|---|---:|---:|---:|
| ⁷Li | 7.0160034366 | 0.649218579 | 0 |
| ⁹Be | 9.012183065 | 0 | 0.842163557 |
| ²⁷Al | 26.98153853 | 0 | 0.019774588 |
| ⁴⁸Ti | 47.94794198 | 0.350781421 | 0 |
| ¹⁹⁵Pt | 194.9647917 | 0 | 0.138061855 |

**VERIFIED arithmetic.** [Signed minor and interval calculation](mix.py) · [Enclosures](mix.log). Use exact defined weights rather than the rounded table. For the electronic [Yb⁺ E3/E2 approximation](https://arxiv.org/pdf/2010.06620),
$$
\kappa\simeq-6.9587623884\times10^{-5},\qquad
t=-\frac{\kappa}{6.95}\frac{Y}{H_0}\simeq1.0012607753\times10^{-5}\frac{Y}{H_0}.
$$
Thus the boxed matched identity needs only Y, the two source ratios and the cosmic kinetic fraction, with no fitted $d_g,d_h,d_\delta,d_l,d_e$ or speed. A strong-sector cancellation is unnecessary for this test. At the inherited central Y the implied mass-ratio drift is −6.81×10⁻²³ per year. At illustrative $d_e=1.6\times10^{-5}$ the leading difference of the two η values is +1.240×10⁻¹⁸. These amplitude examples need independent assumptions. Neither is a detection.

**REFUTED robustness of a simpler recipe.** With $F_A=1$, the isospin and electron charge differences are proportional. Four materials then suffice and give κ ≈ −0.0003310. Restoring actual masses to that recipe leaves a light-quark contrast ≈ 0.00003213. A relative quark slope near 10.27 times the electromagnetic slope can erase its signal. In the five-material recipe rounding mass fractions to six decimals leaves ≈ 2.45×10⁻⁹ in that contrast, while varying the surface coefficient by 1% leaves ≈ −1.82×10⁻⁷. The latter permits cancellation near −383 times the electromagnetic slope. Isotope impurities, composition-dependent binding, reference transfer, geometrical gradients and nuclear corrections to the clock sensitivity remain **UNRESOLVED**. A more direct but demanding alternative is to measure t through mass-ratio drift with ionization and binding corrections. A static balance alone supplies no independent time record.

**CONDITIONAL measurement priority.** The earliest check with existing data is the Earth-sourced Be comparison breaking the second Ti–Pt degeneracy. For a new measurement, prioritize a signed E3/E2 drift with independent references, epochs and transfer logs. A detected drift large compared with the electron-only budget would require compensation or another origin. Only then can the sign of E3/Cs relative to it discriminate the two response directions. A significant Cs signal when Y is null can also reject the fixed-ratio model. The two-attractor experiment is a separate route to test the one-scalar law. Its required metrology is far more demanding. No forecast of detectability at a particular date follows.
