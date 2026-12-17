# Energy ledger of a finite detector

[Design](closed.md) · [Exact spin checks and bath](probe.py) · [Output](probe.log) · [Coupled evolution](closed.py) · [Constraint tests](closed.log) · [Exchange counterexample](echo/README.md)

Use the [LAW-0239 repair](../LAW-0239/action.md), metric R+R²/(6m²) plus a four-volume constraint. The canonical field σ has U=3M²m²(1−A²)²/4 at zero cosmological integration constant, A=exp(−σ/(√6 M)), with Jordan metric γ=A²g and F=volγ. Thus q=F/vol_g=A⁴=Φ⁻². The inverse power corrects a notation slip in [#518](https://github.com/prabhatg/no-time-physics/pull/518). The squared slope in B's calculation is unchanged. The local gravitational theory is [established](https://arxiv.org/abs/1002.4928), with the [volume multiplier](https://www.sciencedirect.com/science/article/pii/0370269389912513). Its equations alone generate no clicks.

## Include the source and apparatus in one constraint

On each timelike worldline add ∫(p dq−e ds_g), where ds_g is Einstein proper time, e=A h and

    h=m_D + [p²+ω²(q−g_d σ/ω²)²]/2.

Here q denotes pointer position only within the detector equations. The square includes the counterterm and prevents static unbounded lowering. g_d is an extra scalar sensitivity. Pure Jordan minimal coupling has g_d=0. The apparatus stress from worldline variation is a sum of e u_a u_b along those lines. Its exchange with σ comes from ∂σe. In the homogeneous comoving dust approximation n=n₀/a³, with no applied switches,

    3M² H² = σ̇²/2+U+n e,      −2M² Ḣ = σ̇²+n e,
    σ̈+3Hσ̇+U′ = −n ∂σe,    q̇=A p,    ṗ=−A(ω²q−g_d σ).
    d(ne)/dt+3Hne=n ∂σe σ̇.

These equations follow with the lapse varied before fixing proper time. Adding the last equation to the field balance cancels exchange, propagating the first constraint. This is a homogeneous calculation with identical internal preparations per particle. A localized quantum detector also has gradients, recoil, trap stress, readout and binding energy. Those are absent from this fluid model.

Use rescaled units M=m=1 with appropriately rescaled density, field and worldline action as a dimensionless toy. Treat m_D=1 as the rest energy including any constant ground offset. Set ω=1.1, n₀=.01, a=1, σ=±.1, momenta and position zero, expanding Friedmann root. At Einstein time 20 the g_d=.7 detector energy changes by .01951 or .07509. The explicitly integrated work matches these increments. Friedmann, work and the retarded solution pass the 10⁻⁸ absolute budget. The g_d=0 pointer stays at its origin despite changes of A. At matched Jordan proper time 15 the displaced pointer centers give position-only equal-prior error .4953 and coherent amplitude overlap .9258 at effective ℏ=1. Momentum would be more informative at that phase. These are conditional trajectory diagnostics. The homogeneous evolution uses classical mean sources. The clock phase, prepared temperature and final readout remain external.

## Noise, memory and complete positivity

In worldline time dτ=A dt take finitely many such oscillators with forces g_j q_j. The solution is

    q_j(τ)=q_j(0)cos ω_jτ+p_j(0)sin(ω_jτ)/ω_j
           + (g_j/ω_j)∫₀^τ sin[ω_j(τ−u)]σ(u)du.

Substitute in the field equation and integrate by parts. In the locally stationary units A=1 the pointer force is ξ(τ)−Γ(τ)σ(0)−∫₀^τ Γ(τ−u)σ′(u)du. The initial slip is for initially independent unshifted oscillators. For product Gibbs states, ℏ=1, the free noise, symmetric covariance and retarded response are

    ξ=Σ g_j q_j^free,         Γ(t)=Σ g_j² cos(ω_j t)/ω_j²,
    N(t)=Σ g_j² coth(ω_j/2T) cos(ω_j t)/(2ω_j),
    i θ(t)⟨[ξ(t),ξ(0)]⟩=θ(t)Σ g_j² sin(ω_j t)/ω_j.

For varying A these kernels use elapsed Jordan time and the field also sees the derivative of the overall A. This parallels [quantum Brownian motion](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.121.040601). At four frequencies (.6,1,1.4,2) with couplings (.1,.12,.15,.18), T=1, both kernels recur at 10π. The measured coordinate need not recur then. A finite isolated bath cannot be assumed to implement irreversible Markov relaxation indefinitely.

For a fixed incoming detector density Σp_j|j⟩⟨j|, the finite quantum dilation gives K_bj=√p_j⟨b|exp(−iH_total t)|j⟩. Unitarity gives ΣK†K=I, hence complete positivity and trace preservation even with an untouched reference. A chosen pointer outcome is a CP trace-decreasing branch. This statement needs a fixed Hamiltonian and initially independent apparatus. It does not turn nonlinear mean-field backreaction into a linear quantum channel.

An explicit eight-dimensional check uses H_total=H_pair−Z_D+X₁Y_D. The initially unexcited pointer gives I=.04949 on reading X_D at t=2. Pair and pointer contributions rise by .05062 and .08801. Interaction energy falls by .13863. The [independent exchange echo](echo/README.md) goes further, achieving finite local sensitivity with zero baseline energy increase in the pair. The initial resources, external readout and resetting prevent either calculation from demonstrating free continuous records.
