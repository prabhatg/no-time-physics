# Technical supplement · What a local amplitude can predict

## Why the raw forward limit is dangerous

Consider the rigid D4 model with only external unbroken singlets on the probe ray. Heavy fields carry probe charge, so a tree built with only light external legs cannot contain heavy edges. The heavy subgraph would have minimum degree two and hence a cycle. The retained relative ND generator acts as a multiple of the identity in the stack block. The light classical truncation factorizes into free probe singlets and the stack theory. A light cut across r lines separating nontrivial singlet amplitudes needs at least one hard loop on each side, thus at least $r+1$ loops overall. Genuine multiparticle cuts then start above two loops in this channel. This argument would fail for a light field with a direct tree coupling.

At two loops a single light bridge is possible. A stack nonsinglet has no gauge-invariant linear source. In Cartesian singlet coordinates the one-loop two-derivative metric is constant here. Two higher vertices each of degree four joined by one light line are of degree six under a **uniform** momentum rescaling. Identical Abelian cubic field traces vanish and a cubic $F^{\mu\nu}\partial_\mu y\partial_\nu x$ vanishes for an on-shell photon by transversality and momentum conservation. These arguments support a local leading four-derivative coefficient at generic momentum ratios. They cannot license a raw forward limit.

[bridge.py](bridge.py) uses all-incoming on-shell photons and scalars with spacelike transfer $P=(0,Q,0,0)$ and hyper momenta $k=(w,0,0,w)$, $k'=(-w,0,0,w)$. The two hyper exchange routes have denominator $Q^2$. Conservation of the photon stress at each vertex replaces a derivative on the internal line by the corresponding external momentum. With transverse scales L and M and tilt a defined in the code, removing a common vertex factor gives

$$\frac{8 w^4(L^2-Q^2/4)}{Q^2}
\left[M^2+4a^2w^2+(1/4+2a^2)Q^2-
\frac{Q^2M^2}{2(M^2+a^2(Q^2+4w^2))}\right].$$

In fixed momentum units at $L=1,M=2,a=1/4$ the paths $Q=w,w^2,w^3$ give limits 0, 32 and infinity. [Exact limits](bridge.log). The other photon bridge denominators at fixed w have at most a simple singularity in Q for this tilt. Subtract all reducible exchanges at finite transfer first. At order four the remaining local polynomial has commuting soft limits. This calculation exhibits the pole and tests local power counting. It is not a full integration of the nonforward microscopic diagrams.

## Six-point check independent of the radial anomaly

Apply the on-shell Ward construction to $V^+_1 V^+_2 V^-_3 V^-_4 H_{5a}H_{6b}$ in the massless rigid theory with eight unbroken supercharges. Use $V^+=(\gamma^+,\ldots,\phi)$, $V^-=(\bar\phi,\ldots,\gamma^-)$ and hyper scalars of degree one. Compare the general Ward basis in [Elvang, Freedman and Kiermaier](https://arxiv.org/abs/0911.3169), there used for maximal theories. At degree six and at the symmetric hyper origin, each of the two Grassmann species has degree three. Multiplication by the two Q components forces their wedge. The remaining one-form lies in the kernel of the two conjugate contractions modulo the two Q directions. Two independent representatives are

$$m_i^I=[12]\eta_i^I+[2i]\eta_1^I+[i1]\eta_2^I,\qquad i=5,6.$$

Work on $\langle34\rangle[12]\ne0$. Set the first two Grassmann legs to zero and extract the top components of both negative photons. This determines every remaining coefficient. A diagonal $m_i m_i$ would require helicity weights needing at least five undotted and five dotted spinors in this projection. A local degree-four polynomial has only four of each. The mixed term exhausts the weights and the reference coefficient is proportional to $\langle34\rangle^2[12]^2$. Thus the vertex is proportional to $\epsilon_{ab}\delta^4(Q)\epsilon_{IJ}m_5^I m_6^J$. This conclusion assumes a local contact, fixed hyper content and the stated unbroken symmetries.

Take 5,6 soft. One obtains the hyper Hessian of the photon coefficient. Taking 2,4 soft instead gives twice the mixed spinor structure, from the two possible species assignments. In canonical variables $f^2=2|\phi|^2$ and $|Y|^2=2\sum |q|^2$ the two Hessians are $2A'/f^6$ and $8B/f^6$. With the crossing sign fixed by one maximal massive pair this yields $8B=-4A'$. This is the same transfer at the origin without postulating the common superspace function. It uses the fact that a zero-momentum insertion differentiates a local coefficient in affine canonical coordinates. See [Cheung et al.](https://arxiv.org/abs/2111.03045) and [Derda et al.](https://arxiv.org/abs/2403.12142) for geometric soft limits. A light pole, connection term or extra hyper tensor could spoil the simple inference.

## Exploratory angular zero

Use two incoming photons (legs 1,3 crossed to the initial state). Keep the same hyper pair 5,6. Compare outgoing scalar pair $\phi_2,\bar\phi_4$ with photons $\gamma^+_2,\gamma^-_4$. Define $(K,Z,X,Y)=\langle3|p_i|1]$ for $i=2,4,5,6$ respectively. The mixed numerator and reference denominator in a consistent external phase convention are

$$P=(K+X)(K+Y)+XY=2XY-KZ,\qquad D=\langle34\rangle^2[12]^2.$$

Momentum conservation gives the second equality. These are labeled channels with resolved internal states and no identical-particle integration factors. [ward.py](ward.py) solves the exterior-algebra constraints by minors and checks 32 generic exact momentum sets plus four physical planar assignments. The 20-column one-index Ward matrix has rank 18. [Output](ward.log)

Take beam energies 8 along opposite z directions. In arbitrary common low-energy units, outgoing $(E,p_x,p_z)$ on legs 2,4,5,6 are $(15/4,3,9/4),(5,4,-3),(6,-6,0),(5/4,-1,3/4)$. All y components vanish. The normalized transverse tuple is $(3,4,-6,-1)$. There is no two- or three-leg pole. P is zero while $|D|/(2E_{\rm beam})^2=3$. Exchange the momenta on 4 and 5 and the corresponding values become 10 and 9. The leading differential intensity ratio changes from **0 to 100/81**. A second longitudinal assignment gives **0 to 25/9**. The [scan](scan.csv) changes the transverse pair to $(-v,v-7)$, keeping the displayed longitudinal components and adjusting energies, so $P/(2E_{\rm beam})^2=-2(v-1)(v-6)$ in planar convention.

![Local channel ratios under changes of transverse share](comparison.png)

The relative intensities use no overall coupling or duration. They assume nonzero reference amplitude, matching momenta, equal flux and calibrated acceptance. A record of only the unordered outgoing momenta cannot distinguish the two assignments. It is a prediction of differential channels for planned bins, with no new observer implementation. A time stamp cannot remedy a missing species label.

A degree-six rival $\epsilon_{ab}\delta^4(Q)[m_5^1m_5^2\langle5|(p_1+p_2)|6]+m_6^1m_6^2\langle6|(p_1+p_2)|5]]$ plus its conjugate preserves the linear Ward test and the reference component but gives normalized mixed numerators −24 and −364 in the first pair of settings. This is an allowed local polynomial test, without a claim of UV completion. The zero is a leading prediction. A nonzero limiting normalized ratio at fixed geometry as the overall energy decreases would contradict it if the local and symmetry assumptions hold.

For complex transverse errors at most .01 per normalized entry, triangle inequalities bound changes in P by .2103 at the node and .1903 after exchange. With independent D error at most .01 and extra amplitude uncertainty bounded by .39 on each normalized channel, the reference still wins in the first case and the mixed channel in the second. These are assumed budgets. At unequal acceptance even the zero-error swap preference can reverse. No physical frequency of success is inferred.
