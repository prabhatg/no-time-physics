# Independent audit · Can a loop certify a shared origin?

I used the [gate](gate.md) before the lead's numerical results. The following controls are exploratory. [Independent code](theorycheck.py) · [log](theorycheck.log).

## A rival with the same occupations and pair scores

Write $q_i=|z_i|^2$, $G_{ij}=\langle i|j\rangle$ for packet overlaps, $a_{ij}=|G_{ij}|^2$ and $T=G_{12}G_{23}G_{31}$. Let all three return probabilities be 1/2. The original packets have $z=(r,-r,ir)$ with $r=1/\sqrt2$. For the third packet replace just the phases of its count basis by

$$
f_0=1,\quad f_{2k}=-1\ (k\ge1),\quad f_1=t,\quad f_{2k+1}=te\ (k\ge1),
\qquad e=\frac{7+4i\sqrt{11}}{15},\quad t=\frac{2i/(3\sqrt5)}{1/4+e/12}.
$$

Both factors have modulus one. This is a fixed diagonal phase plate acting within a degenerate energy space. It can be implemented in an ordinary timed apparatus storing each count in a separate mode. It requires count-selective routing. It introduces neither a shared random variable nor any time variation of the plate. The occupations $2^{-n-1}$ and all return statistics are unchanged. The even and odd contributions to $G_{13}$ become $1/3$ and $2i/(3\sqrt5)$, and those to $G_{23}$ differ just by the sign of the odd contribution.

| Observable | Original | Masked |
|---|---:|---:|
| $a_{12},a_{23},a_{31}$ | 1/9, 1/5, 1/5 | 1/9, 1/5, 1/5 |
| $\Re T$ | 1/25 | 1/135 |
| $\Im T$ | −4/75 | $-4/(27\sqrt5)$ |

Thus population data, source purity, and three unresolved pair comparisons are insufficient outside the constant-return family. Even the rank test below passes on the masked data. No complex tomography was matched. An experiment resolving the two-copy exchange cross term for marks 0 and 4 between packets one and three would see +1/32 versus −1/32 per preparation. A full set of individual density matrices in a common mode frame already determines $\mathrm{Tr}(\rho_1\rho_2\rho_3)$ for product inputs. In that stronger calibration class, a claim of a new three-body signal must address source dependence, transport or measurement errors.

A second exact example uses $z=(0,r,-r)$. Give the third packet phase 1 at zero and $(-7+4i\sqrt2)/9$ at every positive count. The three scores remain 1/2, 1/9, 1/2. The real loop changes from 1/6 to 1/18. This example has an inactive first source. The first example avoids that restriction.

## Two different ways to lose a phase

Rephasing each entire packet cancels in T. If all marks lie at the same total energy, a free change of the time origin has exactly this harmless form. A common change of mark basis also cancels. By contrast, a *different* phase ramp $e^{in\beta_i}$ on each packet changes its return phase. That can model uncertain transport, comparison to local oscillators, or independent start phases on a nondegenerate ladder. It is an actual change of the input relative to the measurement if the comparator is held fixed. It is not a passive coordinate change. With a genuinely degenerate register this ramp needs a physical interaction. An independent overall random phase cannot mimic it.

Let $0<q_i<1$ and assume independently calibrated mark occupations. Define a real matrix H with diagonal one and
$$
H_{ij}=\frac{1+q_iq_j-(1-q_i)(1-q_j)/a_{ij}}{2\sqrt{q_iq_j}} .
$$
For the gate's one-pole packet this is exactly $\cos(\arg z_j-\arg z_i)$. Thus H is positive semidefinite of rank at most two. Conversely a real Gram factorization into planar unit vectors constructs phases matching all the scores and occupations. A common rotation and reflection cannot be fixed by these readings. This is a stronger test on pair data when count histograms are available. It establishes existence of an explanation, not unique preparation.

Independently redraw uniform ramps on every launch. Now each packet is diagonal in the count basis, so a SWAP reads $a_{ij}=\mathrm{Tr}(\rho_i\rho_j)=(1-q_i)(1-q_j)/(1-q_iq_j)$ and the cycle reads $\prod_i(1-q_i)/(1-q_1q_2q_3)$. Substitution gives $H=\mathrm{diag}(1-q_i)+uu^T$ with $u_i=\sqrt{q_i}$. This is strictly positive definite. For three active sources no fixed one-pole phases reproduce the three cross comparisons. At $q_i=1/2$ the pair scores are all 1/3 and the cycle is 1/7, only .00529 below the pure closure prediction 4/27. The determinant of H is 1/2 instead of zero. A same-device two-copy purity measurement is another simple control if independent repetitions of one source are available. The test distinguishes the specified noise law. A generic failure does not identify a fluctuating clock.

## Finite memory and a design using only cross comparisons

Use normalized truncation to D common orthogonal marks starting at zero. This requires either physical conditioning or heralding with all failures counted. At maximum return probability h the probability outside the bank is at most $h^D$ for each device. The infinite overlap equals the truncated overlap times the geometric mean of retained probabilities, plus a tail of modulus at most $h^D$. Thus each overlap changes by at most $2h^D$, each pair score by $4h^D$, and a triple product by $6h^D$. These bounds also carry through averaging. Coherent wrapping to the first port or nonuniform measurement acceptance requires a different calculation. An ordinary timed source with the same packet amplitudes has identical endpoint statistics. No count bound certifies physical elapsed duration.

For a prospective calibrated test take $q_i\in[.49,.51]$, $D\ge16$. If all three sample SWAP means lie within .055 of 1/3, select the uniform-ramp model over the fixed one-pole model. For 8,000 independent outcomes ±1 per pair a Hoeffding union bound gives probability at most $6e^{-6.4}<.01$ of any error exceeding .04. Given those tolerances and the finite tail, the gate's H off-diagonals in the acceptance region must lie in [.12139,.71597]. The determinant $1+2xyz-x^2-y^2-z^2$ is separately concave, hence minimized at a box corner. The [rational calculation](theorycheck.py) using unrounded endpoints gives minimum .084518 or larger, excluding fixed origins within the proposed family. All allowed uniform-ramp scores lie less than .015 from 1/3, including truncation. The error bound therefore holds in both directions under the two specified models. Calibration costs, packet matching, alignment, drift, unresolved loss and detector errors are additional. The script checks 400 fixed triples and direct independent finite phase averages. No laboratory observations enter those checks.

## Causal interpretation

Permuting three independently prepared inputs at a comparator is a joint measurement. The existence of a measurable cyclic phase requires neither a signal circulating between the sources nor a directed causal cycle. Reversing the permutation conjugates T at unchanged preparation order. Full packet conjugation reverses its imaginary part too. A signed loop can encode handedness of the analyzer. Establishing influence between source events requires an intervention or a verifiable physical dependency. Orthogonal record alignment, delay compensation, coincidence selection, and support recoil must be included in any claim that the comparator uses no shared clock.
