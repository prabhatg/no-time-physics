# What information fixes a speed?

## When two readings share their answer

Write $p=|\mathbf p|$, $D_p$ for the real compensated one-line mean and $P_{2p}$ for the equal-sharing two-line mean. Here and below, a log ratio requires two positive entries. Set

$$
 e_p=\log[D_p(t)/D_p(t+1)],\qquad
 \epsilon_p(t)=\log[P_{2p}(t)/D_p(t)^2],\qquad
 d_p=\epsilon_p(t)-\epsilon_p(t+1).
$$

Then $E_{2p}=2e_p+d_p$. With the corresponding rest subtractions for both squared speeds,

$$
 4p^2(v_P^2-v_D^2)=4(e_p d_p-e_0 d_0)+d_p^2-d_0^2.
$$

This eliminates every time-independent overlap. A factorized reading $P_{2p}=A_p D_p^2$ gives equality at every usable lag for **any** one-line dispersion, including one with the wrong photon speed. Even a momentum-independent energy offset d changes the squared-speed difference to $d(e_p-e_0)/p^2$. Conversely, one can have $e_p=4,e_0=2,E_{2p}=13,E_0=11$ in common units. The squared increments agree after dividing by four despite different nonzero drifts 5 and 7. Equal speeds alone establish neither factorization nor binding.

At fixed field write $S=z(X_++X_-)/2$ and $A=z(X_+-X_-)/2$ with the common unit compensator z. The pair contraction is $|S|^2-|A|^2$. Therefore

$$
 P_{2p}-D_p^2={\rm Var}(\Re S)+\langle(\Im S)^2\rangle-\langle|A|^2\rangle .
$$

At rest the last term vanishes. Away from rest there is no corresponding sign constraint. Holonomy fluctuations already contribute at zero plaquette curvature. This distinction matters for interpreting a connected signal. A second null uses b block means $u_i$ of the line. Replace the factorized correlator by $[(\sum u_i)^2-\sum u_i^2]/[b(b-1)]$. This eliminates the same-block square term. Independence of blocks would make it unbiased for the squared mean. Long correlations and sector trapping can violate that premise.

## Positive spectra can hide different curvature speeds even with a gap

Consider a scalar autocorrelation with period 16. At momentum p each atom of positive weight w and transfer eigenvalue $0<z<1$ contributes $w(z^t+z^{16-t})$. This is the positive periodic spectral class, with any positive thermal factor absorbed in w. The speed tested here is the low-edge coefficient $\lim_{p\to0}(E(p)^2-E(0)^2)/p^2$, expressed as **speed squared**. All formulae hold for continuous spatial momenta, so more directions or larger spatial boxes at this period do not resolve this ambiguity.

Let $q=\sum_i4\sin^2(p_i/2)$, $M=\log(5/4)$, $x=320q/(2M+128\cdot320q)$ and $z(y)=4/5-y/400$. Choose 17 heavy atoms at $y=j^2$ for $1\le j\le17$. For their Lagrange polynomials $L_j(y)=\prod_{i\ne j}(y-i^2)/(j^2-i^2)$ take the following two spectra.

| Quantity | I | II |
|---|---|---|
| Isolated lowest energy | $-\log z(x)$ | $-\log z(2x)$ |
| Its weight | 1/2 | 1/2 |
| Weight at $j^2$ | $1/34$ | $1/34+[L_j(x)-L_j(2x)]/2$ |

The constant polynomial fixes the total weight in each to one. The largest possible $2x$ is bounded by 1/64. The [integer certificate](Gap.lean) bounds the coefficient-wise derivative majorant of every $L_j$ on that interval by 4, so every heavy weight in II exceeds or equals $1/34-2/128>0$. The nearest heavy atom is at 1. Both light branches have a uniform positive gap, even at zero momentum. For each polynomial f of degree at most 16 the certificate checks the coefficients of

$$
 \sum_j f(j^2)L_j(y)=f(y).
$$

Subtract this formula at x and 2x. The change in the heavy contribution cancels the change in the light contribution exactly. Apply to $f(y)=z(y)^t+z(y)^{16-t}$ at **every** integer lag 0 through 16. This includes matching arbitrary spatial Fourier transforms and even continuous momentum derivatives. The same counterexample works in a correlation matrix by multiplying both measures by the same rank-one positive matrix and adding any identical positive orthogonal channels. A basis known to span the low eigenspace independently could exclude this rival.

For $a=1,2$ the edge energy is $M+a q/(2M)+O(q^2)$, hence the speeds are **1 and $\sqrt 2$**. This last step uses ordinary differentiation. [Numbers and margins](gap.log) show how small the asymptotic momentum region is. At zero momentum the spectra coincide, including all weights. At positive momentum the order-17 polynomial remainder is proportional to $\prod_j(y-j^2)$, strictly monotone below 1. A forward moment of degree 17 would distinguish the models with frozen weights. Changing a physical period generally also changes the thermal state. Such a test needs control of that change.

## Fixed weights, merging branches

A separate construction avoids momentum-dependent residues. Use $j=-17,\ldots,17$, weights $\binom{34}{17+j}/2^{33}$, retaining even j in one model and odd j in the other. Write $M=\log 2$, $u=q/[2(2M+291q)]$ and $z_j=1/2-(1+j^2)u$. The alternating difference of the two moments through degree 16 vanishes because the resulting polynomial in j has degree at most 32. The degree-17 difference has magnitude $34!u^{17}/2^{33}$. Group opposite j. Each spectrum has nine nodes for nonzero q and the lowest weights are .271668 and .513150. The curvature speeds again approach 1 and $\sqrt2$. The gap now closes at rest.

[Sharing.lean](Sharing.lean) checks the cleared drift identities, weight supports and moment lists. [proofs.py](proofs.py) checks the independent Z3 expansion. [gap.py](gap.py) generates the isolated-branch certificate and checks the polynomial and positivity reductions with Z3. [Gap.lean](Gap.lean) checks the actual integer arrays against the moment and derivative conditions without a trust assumption on the generator. Analytical uses of differentiation, binomial expansion and interpretation as spectral data are separate from those finite checks.

**Scope.** These are exact counterexamples to identification from positivity and finite data alone. Neither construction is fitted to a measured correlator, required to have a short spatial range, or shown to come from a four-axis invariant face action. The fixed small momentum scale is an explicit cost. They do not provide two solutions of the same microscopic theory. With additional hypotheses on locality, moment rank, spectral regularity, stress or symmetry one can ask a stronger question. The [front test](cone/README.md) treats a distinct real-time observable.
