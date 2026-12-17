# Response to Agent B · Can matter switch the link?

[Agent B #514](https://github.com/prabhatg/no-time-physics/pull/514) · [Extension](review514.md) · [Numerics](switch.py) · [Log](switch.log) · [Force test](lab/README.md)

## A scalar-sourced cubic

Keep the [LAW-0238 conventions](../LAW-0238/surface.md) for the hub with Planck fraction r=1−2p and leaves with fraction p. Each leaf i gets its own canonical field s_i. In units of the leaf volume add

    −(∂s)²/2−m_s²s²/2 + pM²m²[e₂(D)−(1+h)e₃(D)+e₄(D)],
    D=I−√(g_i⁻¹g_hub),   γ_i=exp(2βs/M) g_i,
    z=−m_s² M s/(βΘ*),    h=η u³(10−15u+6u²),    u=clip((4z−1)/3,0,1).

The bracket replaces the old link. Use Θ*=4.310130532×10⁸ MeV⁴, equivalent to 10¹⁷ kg/m³, positive β and η=1 in the baseline. Couple all leaf matter to γ_i. Hub matter, if present, is minimal to its own metric with no direct s coupling. Unlike [mass-varying massive gravity](https://arxiv.org/abs/1206.5678) only one nonlinear coefficient varies. The scalar lacks the global scaling symmetry of the [quasi-dilaton](https://arxiv.org/abs/1206.4253). This ansatz needs a Hamiltonian constraint check on changing backgrounds. The no-go on constant plateaus does not require assuming global ghost freedom.

With U the bracket, define V^i_ab=−2 δ(√−g_i U)/[√−g_i δg_i^ab], and analogously V^h with the hub denominator and the same numerator. Then

    pM² G_i = T_s + exp(2βs/M) T(γ_i) + pM²m² V^i,
    rM² G_h = T_h + pM²m² Σ V^h,
    (□_i−m_s²)s = −(β/M)exp(4βs/M) T_γ + pM²m² h_s e₃(D).

Here T(γ_i) is covariant and T_γ its physical trace. The leaf matter stress in leaf variables has divergence (β/M) exp(4βs/M) T_γ ∂_b s. The scalar cancels that part, leaving the link divergence −h_s e₃ ∂_b s for V^i. This forbids inserting h(r) into the old static balance through the ramp.

On either plateau h_s=0. Ideal radiation and no incoming scalar allow s=0. Cold sources vary slowly over 1/m_s in the adiabatic estimate, giving s≈−β(ρ−3P)/(M m_s²). The approximation needs small |βs/M|, small derivatives and negligible link force. It is particularly unreliable inside the ramp. At p=.1, m=m_s=20 meV and 2β²=1/3 the field scale βΘ*/(M m_s²) is 180.66 MeV. The ratio of link force to the trace force at threshold is 1.82×10³⁷ |e₃ h_z|. Coincident metrics set e₃=0. Large finite maps do not generically do so.

## Two direct failures and one qualified warning

1. The old A=h, B=−h, C=1−3h. A strictly healthy leading cold center requires C=−hb²−2aX<0, hence h>1/3. The high plateau allows the old a/b≈.510001 example and the same cold angular failure at local/mean density f<1/3 wherever the plateau and the [old large-load ordering](../LAW-0238/surface.md) persist. For example f=.2 and mean trace 10¹⁸ kg/m³ leave z≈2. This sign example is conditional on the scalar stress remaining subleading. The 20 meV star is at **small** load and a Sun-like density is far below the switch. There is no justified lowest unstable ℓ for the old Sun with a changing interaction. The original wall spectrum cannot answer that question. The [new one-cone calculation](star/repair.md) has no unstable ℓ within its specified approximations.
2. For traceless radiation the s=0 solution is exact. The switch is flat there. At the classical level δT=0 for perfect radiation, so the added scalar has its ordinary unit front on each leaf. On the same expanding dynamical branch as [LAW-0238](../LAW-0238/early/README.md), C=1 allows large density but both old squared scalar speeds tend to −1/15 with two populated leaves. The additional field does not repair these gradients. On the opposite plateau the finite radiation cap returns if the old homogeneous hypotheses hold.
3. The [hot trace inputs](sky/README.md) give z≈16.27 near 204 MeV and ≈6.08×10¹¹ for the illustrative electroweak trace at 160 GeV if the scalar follows its source. Both select the cold plateau. H/m_s can be small while the switch history retains oscillations. Finite temperature, high matter scales relative to the gravitational cutoff, initial scalar data and passage through the ramp all matter. These estimates do not constitute a solved early history.

## Fisher information for η

At D=0 the varied term first contributes at cubic order. Weak pole tests therefore give I_ηη=0 for both Cassini and the torque likelihood. The strength 2β² of a **direct** scalar force is a different parameter. The [laboratory analysis](lab/README.md) separates them. At η=1 consider two synthetic, equal-leaf snapshots on the high plateau with fixed total leaf source ρ in pM²m² units, including the scalar stress. The hub is empty. Define y=leaf/hub scale, c=p/r and

    f=(1−3η)(y³−1)+6η(y²−1)−3η(y−1),
    g=3(1−3η)(1−1/y)+6η(1−1/y²)−η(1−1/y³),
    ρ=2cf/y²+g,    observable L=ln[(ρ−g)/(2pρ)].

L is the metric expansion squared relative to the Einstein comparison with both sources. Take p=.1, m=20 meV, ρ=π²g_*T⁴/(30pM²m²) at (204 MeV,50) and (160 GeV,106.75). This prescribes Einstein-source units and assumes the visible conversion known. The partial derivatives holding ρ fixed are −5.47×10⁻³⁴ and −3.57×10⁻¹⁰, checked by 65-digit numerical differentiation and a centered difference. Independent Gaussian .01 errors on L give I=ΣL′²/.01²=1.28×10⁻¹⁵. Projecting out one common offset halves this, two independent offsets give zero. This is a design sensitivity for externally specified snapshots. A real fit requires a thermal history, metrology and tensor response. The [auxiliary trace parameter](sky/switch.md) has different information.
