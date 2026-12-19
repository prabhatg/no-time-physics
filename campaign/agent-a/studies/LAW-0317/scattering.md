# What the ports can carry

## Exact conservation and the rival

[Port scattering](routes.py) puts one transforming port on each entire source-to-tip path. At a vertex with exactly two occupied paths use
$U=(I+iX)/\sqrt2$ on the neutral radiation and charged pair states, for either orientation. Everything else passes unchanged. Charge and both light-cone sums agree by construction. The radiation momenta are (5,0) and (0,5), the two masses 2 have (4,1) and (1,4). A spectator and the empty state complete six letters. A 36-dimensional calculation checks swap symmetry, unitarity and conservation, including a two-vertex test on an entangled input. The path labels solve a symmetry problem at the price of a global assignment. No electric energy is included in this particular network.

With k common interior vertices on two chosen paths, the pair probability is $\sin^2(k\pi/4)$. The relative phase and the record of each collision matter. In the six-event orders one chain has no distinct path preparation. Each host receives weight 1/720, with uniform distinct ordered paths conditional on availability and zero yield on that failed preparation. Across 10,038 ordered cases the two coordinate schedules agree within 1e−10. [Exact encounter weights](routes.log) and [independent rival replay](rescue.log) give the following per preparation.

| Equal one-encounter calibration | Probability | Extra assumption |
|---|---:|---|
| Same U | 17681/43200 = .40928 | Common orientation |
| Adjoint U at any fork | 91909/302400 = .30393 | Phase sign from outdegree |
| Hadamard | 64997/302400 = .21494 | Different second column and phases |
| Persistent distinguishing mark | 11929/37800 = .31558 | Dephasing record |

On 124365 the paths 0–1–2–3–5–7 and 0–1–2–4–6–7 meet twice internally. A stem followed by a split gives one versus zero for the first two rules. The phase-sign rival costs a discrete rule and no fitted scalar. This is a direct falsifier of uniqueness from one collision. A perfectly distinguishable marker removes the interference. With external survival probability s independent of branch, every inclusive yield scales by s. State-dependent loss requires recording the missing branch.

**Physical limitation.** Continuous independent coordinates give timelike covers almost surely. A null momentum cannot be identified with the tangent to such a cover. A massive ray with a fixed slope also almost surely misses a specified point. Matching internal momentum labels does not give free propagation. On a separately supplied periodic ring, speeds ±1 and ±3/5 first all coincide again at T/L=5/2 and x/L=1/2. That is a kinematic control with a prescribed metric.

## Electrical work

[Field calculation](field.py) tests an isolated segment. Exterior fields f are equal and the interior becomes f+q for a pair (q,−q). The difference in the two electric energies is $d=(f+q)^2-f^2$ in these units. A moving support carries the field change $(ud,d/u)$ in plus/minus components. With incoming (a,b) the positive residual must obey $(a-ud)(b-d/u)\ge4m^2$. The product follows by splitting the residual with complementary fractions x and 1−x for equal masses. The condition is also sufficient for real on-shell momenta, by solving $x(1-x)=m^2/[(a-ud)(b-d/u)]$. See [Lean identities](Scatter.lean).

At m=2, creating a unit segment from zero at a=b=5 and screening a unit segment at a=b=3 both saturate threshold. Decreasing the incoming value by one closes the channel, increasing by one opens the kinematic region. A 12-state gate mixes only the two selected equal-energy basis states. Expected field work is +1/2 and −1/2 respectively, compensated by matter. The gate commutes with both Gauss constraints and total energy. These are exact prescribed resonances. The input field coefficient here is one, whereas the subsequent cover comparison uses R/2. The support and its momentum transformation are supplied. Boosting radiation alone with u fixed changes the test.

## Finite mass shells

[Integer experiment](shell.py). For $P^+=(a), P^-=(b)$ in grid units, the outgoing plus component solves $b d^2-abd+ak=0$ with $k=n^2$ for spacing $m/n$. An integer solution needs a square discriminant $z^2=ab(ab-4k)$. Rational roots also require that integer square. Factoring $(ab-2k-z)(ab-2k+z)=4k^2$ enumerates candidate products. On the open box $(2n,4n)^2$ all channels are open over the reals. Two channels sharing an irrational plus component have identical monic quadratics by subtraction, hence identical a and b. Thus the irrational labels alone cost twice the number of nonsquare inputs.

| n | Inputs | Exact integer | Exact rational | Rounded outgoing labels | Worst relative squared-mass error |
|---:|---:|---:|---:|---:|---:|
| 31 | 3,721 | 0 | 0 | 188 | 57/961 |
| 120 | 57,121 | 79 | 113 | 774 | 7/450 |
| 256 | 261,121 | 1 | 3 | 1,660 | 247/32768 |
| 1024 | 4,190,209 | 1 | 3 | untested | untested |

[Exact log](shell.log). Rounding one particle and using the complement for the other preserves both totals. If p,q are its exact components, the product error is at most $(p+q)/2+1/4$. Complementary sharing implies $p+q\le\max(a,b)\le4n-1$, so the relative error is below $2/n$. This introduces a mass width. No inference about the probability of a physical collision follows from counting open channels.

In the frozen 0–25 box a boost by five takes (5,5) to (25,1). The integer channel disappears. Adding (20,1/5) and (5,4/5) restores this individual case. No finite list contains the whole noncompact orbit of a nonzero null component. Rank invariance of geometric samples cannot fix that spectral failure.
