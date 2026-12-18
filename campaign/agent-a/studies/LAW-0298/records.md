# Independent readings of time, distance and coherence

[Predictions](transfer-plan.md) · [kernel and probability intervals](slab.log) · [separate count dynamics](cone.md)

## Same surface speed, two independent differences

Take the hard-projected N=4 slab with hopping energy J, actual cubic spacing a, and supplied $\hbar$. Look along $k=(p,0,0)$ with dimensionless p. Vary the Wilson factor to $t=r(1-\cos p)$ and the spin generator to $J\sin p[1+u(1-\cos p)]\sigma_x$. The common small-wave-number speed is $Ja/\hbar$ at every setting below. Use the same spectral filter to isolate the two unpaired branches, distinguished from the paired bands by their lower absolute energy at each fixed p. The ideal filter uses a calibrated spectrum. It is not a spatially local instantaneous measurement.

**Time.** Prepare a spin-up single excitation along z in the two-state branch, with both signs of energy accessible relative to an empty reference in this number-conserving projected model. A spin-down detector records probability $\sin^2(E\tau/\hbar)$ with E the positive branch energy. At $p=\pi/2$ the first full probability period is $\pi\hbar/[J(1+u)]$. At a filled negative-energy sea an equivalent frequency requires a particle-hole protocol. The independent finite-box ratio of charged to neutral gaps in [the interacting test](island.md) gives a neutral period $2.930\times10^{50}$ times the charged period at $g/t=1000$. The two instruments belong to different specified preparations.

**Physical distance.** A local source on A₁ projected onto both signs has momentum residue $R(p)=1/(1+t^2+t^4+t^6)$. The transverse zero-momentum choice requires a plane source or averaging. Its spatial Fourier coefficients along the cubic x axis give the equal-time projected kernel. The decay in physical x differs from decay in the layer label. Simple poles occur at $t=e^{i\pi j/4}$ for $j=1,2,3,5,6,7$. Put $b=1-t/r$. Each pair $z=b\pm\sqrt{b^2-1}$ has one root inside the unit circle. The largest inner modulus sets the limsup envelope length $\xi/a=-1/\ln|z|$. Distinct simple poles with nonzero residues give this rate even with oscillatory cancellations at selected separations. This is a projected response length. No mass gap follows from it.

| Input (r,u) | Period in units πℏ/J | First-layer residue at π/2 | Spatial envelope in cubic steps |
|---|---:|---:|---:|
| (1,0) | 1 | 1/4 | 1.4808236581 |
| (2,0) | 1 | 1/85 | 2.3490373250 |
| (1,1/2) | 2/3 | 1/4 | 1.4808236581 |

Both changes use local finite-range terms. Thus a speed calibration cannot substitute for either held-out test. Ratios come from records after supplied phase, momentum and distance calibration. The Hamiltonian supplies evolution and the grid supplies lengths. Doubling the assigned tick rate while halving the tick duration leaves the observed count unchanged. Absolute time, Planck's constant, a gravitational coupling and an absolute ruler remain inputs. The relaxation or arrow of time has not been derived.

## Distinguishing the two boundary interactions

The isolated one-fermion response is identical for both caps. Measure the projector on $(|0\rangle-|q\rangle)/\sqrt2$ at one cap in repeated independent ground-state preparations. It has ideal probability 1/4 on the original G and 0 on the repair. At $g=10^6$ the [reset bound](dynamics.md) gives $\sqrt{q_x}\le28/999889$. Trace distance to the original pure ray is at most $\sqrt{q_x}$, giving probability above .249. For the repair the projector is orthogonal to G so its probability is below $10^{-9}$. This coherent detector exchanges four fermions and requires a calibrated phase reference. The apparatus must compensate their number modulo 32 if that symmetry is exact. Without such a reference, occupation counting alone still distinguishes the two ground states but loses phase sensitivity.

With 54 independent preparations, reject the original if there are zero hits and reject the repair if at least one occurs. The two error probabilities are bounded by $0.751^{54}<1.93\times10^{-7}$ and $54\times10^{-9}$ respectively. Both lie below one-sided five-sigma size. [Arb](slab.py) verifies the inequalities. The design depends on these exact hypotheses, ground-state preparation, negligible backgrounds and ideal readout. A false hit probability comparable to the bound invalidates it. No achieved laboratory significance is claimed.

Preserve the [synthetic four-line test](../LAW-0292/tests.md) of 0.369502 ± 0.004827 versus independent 0.018641 ± 0.001353 over 10,000 trials. With every triple independently calibrated at 0.050449, the fourfold cannot exceed that ceiling. Correlated gate loss can counterfeit excess under marginal calibration. Register randomized tags before common gates, blank runs, unresolved outcomes, all starts and reversed channels. That four-line test and the new quartet projector probe different systems.

## Dynamics and equivalence

At fixed baseline the [past-cone model](cone.md) predicts that a count residual changes the following expansion and hence the next exposed volume. An independent-geometry model with zero conditional response can fail this test. An unrestricted fundamental metric with identical response laws can reproduce the joint records. For any statistic T and outcome set A, the observed probability is the record probability of the preimage $T^{-1}(A)$. Equal record laws make these equal, including adaptive choices if the intervention laws are included. [Lean](Wall.lean) proves the finite weighted version. Kinematic counts alone cannot identify the underlying ontology.
