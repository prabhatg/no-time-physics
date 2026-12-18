# Measurements on the same growth law

[Assay](assay.py) · [Exact fractions](assay.log) · [Certified readout](challenge.log) · [Slab and gravity](flow.py) · [Numbers](flow.log)

## What can actually be counted?

For a coherent class sum let T be the total unit feature vector. Measuring coordinates j gives $|T_j|^2$. Report the probability of obtaining a coordinate of the requested size per preparation. Conditional on that size, sample three different events uniformly from the displayed type. This can be done with the recorded type alone. It is a biased instrument for the underlying order. A different filter at k=d projects onto the full-size coordinates, attenuating each by $\sqrt{s_P/s_{\max}}$, and outputs a class flag. On each normalized class vector the success amplitude is $1/\sqrt{s_{\max}}$. The missing branch completes a valid quantum operation since every coefficient is at most one. The conditional flag weights are proportional to squared class amplitudes. At k=2,d=3 different classes coincide and there is no such universal filter. The separate “changed class closing” diagnostic in the log just re-prepares a normalized diagonal ensemble. A deterministic perfect copier would contradict the overlap.

| Readout and size | Accepted | J=0 | J=1 | J=2 | J=3 |
|---|---:|---:|---:|---:|---:|
| Flat diamond, uniform triple | 1 | .757143 | .188571 | .051429 | .002857 |
| k=2, stem of size 3 | 0 | — | — | — | — |
| k=3, size 3 | .171674 | .407968 | .093841 | .489463 | .008727 |
| k=4, size 3 | .209527 | .010586 | .072639 | .330596 | .586179 |
| k=4, size 4 | .067028 | .028351 | .098137 | .372719 | .500793 |
| k=3, filtered flag | .132783 | .395593 | .121327 | .474617 | .008463 |
| k=4, filtered flag | .048059 | .031263 | .127279 | .366922 | .474536 |

J counts comparable pairs. Stem-coordinate rates and flags have [Arb enclosures](challenge.log). In particular the size-four k=4 lab coordinate occurs in .000902871 of all preparations, .0134701 of size-four successes. This is distinct from both the class-event diagonal and its nonzero cross. To test on qubits, embed the 1+2+5+16 coordinates in five qubits, use an orthonormal basis of the reached subspace and complete the certified isometry to a unitary with blank modes. In optics use a 24-mode interferometer. In 100,000 ideal preparations expect about 90 lab coordinates with binomial standard deviation 9.5. Include every failed flag and detector loss. This tests the chosen amplitudes. No natural source or energy cost for that circuit has been derived.

## Drop symmetry of amplitudes separately

Give distinct histories orthogonal records. From each labelled state choose an ideal with probability $p^{\Delta L}(1-p)^{\Delta I}$. The Bernoulli closure argument normalizes this exactly. Arbitrary history-dependent phases multiplying the square roots change no diagonal event. Natural histories of the same order have the same probability. The cylinder measure is consistent and every observable made from the presence of stems is label invariant. General non-diagonal measures are still open. For comparison let only the lexicographically first maximal deletion class survive for each child, splitting probability equally among retained child classes. Every parent keeps its greatest extension. This tree is a weaker final-class rival that breaks history symmetry.

All reach the 318 size-six orders including 101 lab geometries. The respective five-event mask probabilities for p=1/2, p=.1 and the tree are 1/128, 531441/1250000000 and 1/120. Counts below refer to a uniform triple within the whole six-event order, with all preparations retained. [Exact census and bisection](assay.py) use the same depth for pair calibration and the held-out triple test.

| Law | Pair fraction | J=0 | J=1 | J=2 | J=3 | Any two labs | Triple TV from flat |
|---|---:|---:|---:|---:|---:|---:|---:|
| First parent | .719123 | .059526 | .128805 | .406442 | .405227 | .132404 | .757383 |
| p=.5 | .648712 | .067737 | .261603 | .327448 | .343213 | .220917 | .689406 |
| p=.1 | .112646 | .707713 | .258047 | .022826 | .011413 | .194443 | .078032 |
| p=.0897346728… | .1 | .736406 | .236270 | .018242 | .009082 | .170193 | .053923 |

Monotonicity under common uniform link draws and the strictly increasing chance of the first direct comparison give a unique p for this calibration. For any fixed positive p, points separated by d births fail to compare with probability at most $(1-p)(1-p^2)^{d-1}$ by considering direct and independent two-hop paths. Summing over pairs bounds the mean incomparable fraction by $2(1-p)/(p^2(n-1))$. Thus almost all pairs, in probability, become comparable at large n. This is a failure for uniformly sampled large flat diamonds. It says nothing about a different sampling rule, varying p or a prescribed curved universe. The tree has only been scored through six.

Use [the existing run plan](../LAW-0307/instruments.md) to reject **layering**, not to choose among these new rows. With per-comparison error at most .01 the probability of exactly one comparable pair lies below or at .03 under layering and at least $33/175-.03$ under the flat model. At least 12 positives in 131 independent triples gives false alarm ≤.00062016 and miss ≤.00920932. Keep triples independent including faults. Never select successes after inspection. For stem data, fit a separate model of the acceptance process before interpreting this as a spacetime test.

**Bell test.** Neither amplitude solving nor a labelled probability measure specifies independent settings and local outcome maps. The primary three solutions have zero support for mask 86. Even the tuned extension cannot record its presence sharply. A single fixed register readout with independent settings and local responses has CHSH ≤2 by the four-sign identity, as does the classical measure under those assumptions. Neither statement excludes incompatible measurements on extra state space. Test the programmed register against a separately prepared Bell pair with score 14/5 from [306](../LAW-0306/README.md) and the [electric interaction](../LAW-0307/apparatus.md) with 2.088539 at independent efficiency .85. Choose settings after heralding, space-separate stations in a physical Bell design and assign +1 on missing outcomes. Conditioning on later geometry that depends on settings invalidates that comparison. No order-only value above two has been derived.

## Can the invisible tail carry stress?

A finite hidden order admits the [signed layer operator](../LAW-0302/spectrum.md) at every r above the earlier inverse threshold about 1.690196. Write $b=1/(2\pi\sqrt6 r^2)$ and let X on past pairs have entries $3b,-4b,0$ at interval cardinalities zero, one and larger. With $D=\sqrt6/4$, $c=\sqrt6/(2\pi)$ and rounded $U=.344043410837$, put $G_m=DI+X+c\log(I+UX)$ and $K=G_m^{-1}$. These finite polynomials exist by nilpotence. Neither Poisson statistics nor a positive continuum spectrum follows. The [earlier sign obstruction](../LAW-0305/effective.md) survives.

Inject a unit source on the first hidden tail point. At r=4 the first two off-diagonal responses along the chain are .01381677 and −.01842579. For K they are −.03684473 and .04996675. Both operators have zero such responses on the antichain. This uses the same prefix, depth and total stem state. Consequently **no linear operator on that record quotient can reproduce the signed response on all these orders**. Even a nonlinear deterministic estimator fails on identical data. The measure-only observer with full order access can compute it, but matching a single pair statistic does not give the spacetime sampling or scale needed to apply continuum formulas.

The laws have neither a matter action varying with a metric nor an energy observable. Adding a conserved spectator with energy zero or E leaves order statistics unchanged. No stress normalization follows. Use [the null benchmark](../LAW-0305/sources.md) with no adjustable relative coupling. In units $c_{\rm light}=\hbar=1$ take conserved $T_{uu}=f(s^2+e^2)$ and $a''=-4\pi GT_{uu}a$ with initial radius one and zero slope. For prescribed affine width U and $4\pi G(s^2+e^2)U^2=.04$ let $z=.2\sqrt f$. A flat-calibrated fourth-root volume clock reads $[3(1-z\cot z)/z^2]^{1/4}$ at fixed central duration, whereas the transverse length ratio is $\cos z$. At full strength these are 1.00066855 and .98006658. At quarter strength they are 1.00016678 and .99500417. Optical loss after focusing cannot imitate the latter radius merely by reducing detected flux. G, beam profile, affine normalization, spacetime, screen and universal coupling are inputs. A second coupling survives scalar-only calibration. These [interval numbers](flow.log) are conditional thought experiments.

## Mirror probe and dark radiation

[307's two embeddings](../LAW-0307/mirror.md) and the [earlier interaction tests](../LAW-0306/mirror.md) retain relocation as the working result for Spin(10) squares and SU(4) quartets over the tested g/t range 1–30. At t=2, g/t=1 compare the A-side low-window weights .428571 and .209017 in the atomic and dimer quartet embeddings. At 30 the latter gives .749375. Probe both sides. Approximate embeddings do not exclude a many-body gap at intermediate coupling.

Replace the cap interaction by a linearized transverse [Grabowska–Kaplan flow](https://arxiv.org/abs/1511.03649) in the same 128-cell open slab. This is a new branch. In lattice units use alternating hopping $r_f=\sum_i(1-\cos k_i),-1$ and opposite diagonal terms $\pm|\sin\mathbf k|$. The hopping block is $r_f I-\mathrm{shift}$. Depth j runs from 0 to 127. Solve $\partial_j A_T=-\kappa\hat p^2 A_T$ with $\hat p^2=4\sum_i\sin^2(p_i/2)$, preserving the longitudinal pure gauge part in this convention. Compare a boundary spike and normalized envelopes $r_f^j$ and $r_f^{127-j}$. Contract the density with $F_j=\exp(-\kappa j\hat p^2)$. For opposite axial momenta ±p/2 the two envelope factors agree for each wall. The truncation residual is $r_f^{128}/\sqrt{\sum r_f^{2j}}$. [Numerical SVD](flow.py) checks both singular vectors in the localized range. Very small printed residuals underflow to zero. At p=π the symmetric state is delocalized.

| Axial transfer p | F63 | F64 | F127 for κ=1 | F127 for κ=.25 |
|---:|---:|---:|---:|---:|
|0|1|1|1|1|
|.01|.993720|.993620|.987380|.996830|
|.1|.532871|.527574|.281129|.728159|
|.2|.081137|.077966|.006326|.282021|
|.5|2.00 × 10⁻⁷|1.57 × 10⁻⁷|3.13 × 10⁻¹⁴|.000421|

Interface columns use κ=1. At .2 the far/near projected density ratio is .006326 for symmetric momenta, .006496 for imposed localization .5 and .008928 at .9. The constant mode survives at any depth. Taking infinite depth first at fixed nonzero Euclidean p instead gives zero. No mass gap is opened by smoothing this vertex. The calculation omits spinor factors, topology, nonlinear gauge flow, anomalies and real-time production. See also [the regulator discussion](https://arxiv.org/abs/1911.10925). As a check against interpreting the factor as a physical scalar propagator, $z e^{-2\tau z}/(z+m^2)$ decreases at high positive z since its derivative has the sign of $m^2-2\tau z(z+m^2)$. An unsubtracted positive spectral integral multiplied by z would be nondecreasing. This conditional objection does not rule out Euclidean regulator use.

For **additional**, light, formerly thermal Weyl species assume separate entropy conservation after relativistic decoupling and no late heating. The [standard thermal benchmark](https://arxiv.org/abs/2006.09380) gives $\Delta N_{\rm eff}=N_W(10.75/g_{*s})^{4/3}$. At 106.75 one, three, sixteen and forty-eight extra species give .046851, .140554, .749619 and 2.248858. With the independent hot X baseline .14055 the totals are .187401, .281104, .890169 and 2.389408. Count overlapping states once. An unpopulated sector adds zero. The Euclidean calculation chooses neither count nor temperature. A CMB-S4 comparison needs an actual thermal history. There is no new stable massive relic, confinement mechanism or measured excess.
