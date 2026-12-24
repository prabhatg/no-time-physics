# Independent physical challenge · LAW-0481

I received the exchange kernel, the proposed rank restriction and questions about its physical interpretation. I used no primary interference scores or analysis code. The central issue is whether an observer measures occupation of a complete single-particle state.

## A conventional preparation reproduces the entire family

Load one ordinary fermion in each of n orthogonal spatial inputs. Give input i an unresolved normalized internal state

$$
|u_i\rangle=\sqrt v\,|0\rangle+\sqrt{1-v}\,|i\rangle
$$

in a common orthonormal basis. Let propagation act identically on each tag. When detection sums over tags, two assignments differing by permutation π contribute the weight

$$
\operatorname{sgn}(\pi)\prod_i\langle u_i|u_{\pi(i)}\rangle
=\operatorname{sgn}(\pi)v^{|\mathrm{supp}(\pi)|}.
$$

Each fixed point contributes one. [Renema et al., Eqs. 1–2](https://arxiv.org/pdf/1707.02793) give the analogous positive-sign construction in optics. The fermionic sign here comes from reordering creation operators. This matches every order, including loss channels acting independently of the tags. No adjustment of the measured spatial transfer matrix is required.

A balanced splitter therefore groups both particles in one or the other output with total probability $(1-v^2)/2$. Double occupation of any **complete** mode remains exactly zero. The tag Gram matrix has eigenvalues $1-v$ with multiplicity $n-1$ and $1+(n-1)v$ once. This rival needs n effective tag dimensions for $v<1$. It cannot provide an unbounded sequence at fixed tag dimension. A finite apparatus can supply that many modes unless separately bounded. For independent pure tags in d dimensions, $\mathrm{tr}(G^2)\ge n^2/d$ requires $v^2\ge(n-d)/[d(n-1)]$ for equal pair overlaps. Calibrate d independently before using this weaker, phase-insensitive test.

## Locality and a physical intervention

An initially occupied source mode can transfer its particle to an empty input through number-conserving resonant hopping. A local rotation prepares its tag. Removing an input before propagation preserves all surviving overlaps. Ignoring a detection after propagation need not prepare this smaller ensemble. A physical eraser can route the common component into a pass port and the rest to monitored dumps. All n pass with probability $v^n$, and among passes ideal exchange returns. A preparation-independent intrinsic attenuation with a matched tag-blind loss predicts residual attenuation. Randomly alternate these settings, characterize single-particle transmission and include every dump, missed detection and unresolved pair in the trial ledger. A unitary on tags alone preserves their overlaps. This intervention needs actual control of the proposed tags and cannot eliminate further inaccessible ones.

Degenerate tags permit elastic scattering. Otherwise include drive work, recoil, and energy deposited in dumps. Preparation flags and reservoir resets require local hardware. Multiplication of statistical weights alone specifies no causal signal, dispersion, thermal state or energy budget.

## Copper does not calibrate this kernel

[Porcelli et al., VIP-2, Eqs. 5–7, 15 and 20](https://doi.org/10.1038/s41598-025-25444-z) compare current-on and current-off spectra near 7746 eV. Their 90% upper bounds on $\beta^2/2$ are $2.47\times10^{-43}$ (Bayesian) and $2.57\times10^{-43}$ (modified frequentist), using the same data. This Type II interpretation introduces incoming electrons. Permutation-invariant closed evolution cannot transfer a fixed population between permutation symmetry sectors. The conversion requires a model for fresh encounters, capture, anomalous radiative transitions and detection. The exchange kernel supplies none of these. In particular the splitter probability above is not the probability per copper encounter. The tag model allows ordinary electrons in copper with no anomalous line and arbitrary preparation loss in an atom interferometer. A transfer would require an explicit common microscopic state and injection Hamiltonian.
