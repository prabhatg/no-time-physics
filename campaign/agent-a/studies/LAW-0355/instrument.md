# Is the stress violation a gravitational noise source?

[Independent calculation](instrument.py) · [Numbers](instrument.log) · [Frozen matter experiment](protocol.md) · [Previous conserved probe](../LAW-0354/decohere.md)

**No direct transfer.** In flat signature (+−−−) let the prescribed mixed response be $T^μ{}_ν=\operatorname{diag}(e,t,t,t)$, with $e=w+h/4$, $t=w-h/12$. Write $a=e-t=h/3$, using dimensionless action units per cell until conversion. The divergence is $Q_ν=(∂_0 e,∂_i t)$. Its mixed curl is $∂_iQ_0-∂_0 Q_i=∂_0∂_i a$. A scalar compensator cannot cancel a nonzero circulation. A vanishing ensemble mean does not repair the Bianchi identity on each realization. Directly attaching a stochastic Newtonian potential to e would disregard this constraint. Also, the geometry likelihood scores are ensemble estimators, without an established local material stress interpretation.

## Two ways of supplying missing stress

Work to linear order in a prescribed perturbation about a balanced background. Use physical stresses in these equations and $x^0=ct_{\rm lab}$.

1. **Acoustic reservoir.** For an ideal fluid with perturbations δρ and momentum j, use δP=$v^2δρ$ and 0<v≤1 in units of c. Total density $E=e+δρ$ obeys $∂_0 E+∇·j=0$ and $∂_0 j+∇(v^2δρ-t)=0$. Thus $(∂_0^2-v^2∇^2)E=-∇^2(t+v^2 e)$. The spatial zero mode of E stays fixed. With zero initial perturbations the retarded response at k≠0 to the combination on the right before differentiation is $k\sin(vk x^0)/v$ at positive elapsed coordinate. Unit temporal white power gives variance $k^2[x^0/2-\sin(2vk x^0)/(4vk)]/v^2$. For k=1 and $v=1/\sqrt3$ it reaches 149.10 after 100 units. Resonant growth in this idealization invalidates a stationary infinite-past treatment. Damping, reservoir state and additional fluctuations must be specified. No homogeneous stochastic Λ follows.
2. **Local improvement.** Choose an explicitly compensated total source $S_{μν}=χℓ^2(∂_μ∂_ν-η_{μν}□)b$ and reservoir $U=S-T$, where b is the centered physical version of a. Then $∂^μU_{μν}=-Q_ν$ by commutation. In the cell frame $S_{00}=χℓ^2∇^2 b$. This two-derivative response suppresses long waves. Any compactly supported change gives zero total energy perturbation on a spatial slice. At linear order a metric $g_{μν}=(1+2f)η_{μν}$ gives $G_{μν}^{(1)}=-2(∂_μ∂_ν-η_{μν}□)f$, so $f=-4πGχℓ^2 b/c^4$ with no additional homogeneous perturbation satisfies Einstein's equation. The contact response has support at the local event. A causal rival replaces b by a local relaxation variable obeying $(1+t_b∂_{t_{\rm lab}})b_{\rm out}=b$. Both give identical static response. Complete cancellation χ=0 also respects the source identities.

The second example deliberately pays for an anticorrelated support stress and a coupling χ. It is a kinematic linear completion, without a demonstrated stable positive-energy action or autonomous energy reservoir. No claim that the order selects either model. See [Martín and Verdaguer](https://arxiv.org/abs/gr-qc/0001098) for the distinct problem of induced metric fluctuations from conserved quantum matter.

## Calibrating the centered mark

Set $q=e^{-1}/2$ for Poisson occupancy two. For cubic spatial distance r≤1 the radial density is $4πr^2-6πr^3+8r^4-r^5$. Write I for integration with this weight on [0,1], $p=1-I[(1-r)^2]$, $p'=-I[8r(1-r)]$ and $Γ=\ln(47/45)$. The two conditional mean marks given occupancy two both equal $μ=Γp'/3$. The conditional second moments are

$$
b_1=(Γ/3)^2(p')^2/p,\qquad b_2=(Γ/3)^2 I[(8r(1-r))^2].
$$

The unconditional variances $σ_a^2=qb_j-q^2μ^2$ are .00007577313 and .00007659454. An initial expectation of variance reduction for the second estimator failed. These are distinct estimators, not a conditional expectation of one given the other's inputs.

With N events in N cells let $q_1=\Pr(n_i=2)$ and $q_2=\Pr(n_i=n_j=2)$ for distinct cells. For **any** zero-sum weights the variance per sum of squared weights is $q_1 b_j-q_2 μ^2$. This follows by expanding the square and using multinomial exchangeability. The ratio to the Poisson result differs from unity by less than .00058 in the tested sizes. The branch contrast below has zero integrated mass at every time. A rank-one common mode therefore drops out. Finite periodic windows or missing records that spoil the zero-sum condition require their own covariance calculation.

## A conditional visibility test

Map a centered cell mark into b by multiplying by $ℏ c/ℓ^4$. Assume piecewise constant cells, independent between cells in the Poisson calculation, refreshed in physical time ℓ/c. This conversion and the assigned frame are additional hypotheses. With random grid origin the exact covariance is a product of triangular overlap factors. On smooth windows much wider than ℓ in every coordinate it becomes

$$
\langle f(x)f(y)\rangle \simeq (4πχ)^2 σ_a^2 ℓ_P^4 δ^4(x-y),\qquad ℓ_P^2=Gℏ/c^3 .
$$

The cancellation of ℓ in this expression follows from the chosen improvement. A finite grid multiplies the Fourier power by one squared sinc per coordinate. The [code](instrument.py) checks this filter by Hermite quadrature. The white result is accurate to about three parts in a billion at ℓ=1 nm for the following dimensions, whereas ℓ=10 μm leaves only .75032 of the instantaneous variance. Weak local fields and small perturbations are assumed. No extrapolation to an arbitrarily strong microscopic metric is licensed.

Use the two [LAW-0354 branches](../LAW-0354/decohere.md) with identical mass M and center, and opposite half-deformations. Let $D=\operatorname{diag}(1,-1,0)$, $u=\exp[-(x^0)^2/(2c^2τ^2)]$, and W be a unit-integral Gaussian with standard deviation R on each spatial axis. In units $Mc^2d^2/2$ the stress contrast has components $u D_{ij}∂_i∂_j W$, $-u'D_{ij}∂_j W$ and $u''D_{ij}W$ for 00, 0i and ij. This conserves both energy and momentum and the spatial trace vanishes. The linear phase difference up to overall sign is $\int fΔT^μ{}_μ\,d^4x/(ℏ c)$. The spatial integral of the squared differentiated Gaussian is $1/(8π^{3/2}R^7)$, while the integral of $u^2$ is $\sqrtπ cτ$. For Gaussian classical noise, or to second cumulant order,

$$
-\log(\mathcal V/\mathcal V_0)=\tfrac12\operatorname{Var}(Δφ)
\simeq\frac{πχ^2σ_a^2}{4}\left(\frac{GMd^2}{c^2}\right)^2\frac{cτ}{R^7}.
$$

For M=10⁻¹⁴ kg, d=1 μm, R=10 μm, τ=.1 s and χ=1 the score example gives **9.84×10⁻⁶⁹**, the time-integrated mark gives **9.95×10⁻⁶⁹**, and the statically matched relaxation rival with $t_b=.1$ s gives **7.46×10⁻⁶⁹** for the first mark. The ratio for relaxation is $\sqrtπ z e^{z^2}\operatorname{erfc}(z)$, $z=τ/t_b$. It changes from .159 to .995 as τ changes from .01 to 1 s. A duration scan distinguishes these transfers in principle. None of the values is an experimentally detectable loss in this design.

This is dephasing from unobserved classical histories conditional on a specified completion. A monitored history could permit phase correction. Intrinsic collapse, irreversibility and a quantum noise spectrum have not been established. Branch controls, recovered work, apparatus stress and common backgrounds are assumed to leave no independent which-path records. Physical lengths, time scales, ℏ, G and the preparation and readout are supplied. A fundamental metric remains allowed.
