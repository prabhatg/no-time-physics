# Two free stellar surfaces

[Plan](plan.md) · [Exact checks](checks.py) and [log](checks.log) · [Star integration](star.py) and [log](star.log) · [Propagating repair](repair.md)

**The auxiliary volume action develops a physical curvature singularity at a cold ideal free surface even with a healthy sound speed.** The propagating metric repair instead admits a stable weak compressible example with an unconstrained surface, proved in [the separate analysis](repair.md). The two calculations use different theories and different stellar regimes.

## Auxiliary action on the zero integration branch

In the physical metric γ=q^(1/2)g take a cold isentropic fluid with energy density ρ, pressure P, number density n, s=dP/dρ and dρ=(ρ+P)dn/n. Set t=ρ−3P, q=1+t/(4K)>0, v=dq/dρ=(1−3s)/(4K), K>0. With Einstein density E=qρ−t²/(32K) and pressure Π=qP+t²/(32K),

    E′=q+3(ρ+P)v/4,   Π′=qs+(ρ+P)v/4,
    dE/(E+Π)=d ln(n q^(3/4)),   dΠ/(E+Π)=dh+d ln q/4,  dh=dP/(ρ+P).

Here n_g=n q^(3/4) counts the same particles per g volume. The effective acoustic speed squared is Π′/E′. Both frames have the same light cone. With positive density and 0≤P≤ρ, 0≤s≤1/3 gives a healthy subluminal branch. Above 1/3 a positive E′ and causal propagation require 8Kq(1−s)≥(ρ+P)(3s−1). In particular s=1 fails for every finite K. Even s=.9, K=ρ, P=ρ/4 admits E′>0 with superluminal speed.

For smooth spherical equilibrium use the Einstein metric lapse exp ν, areal radius r, A=1−2GM(r)/r. Then M′=4πr²E, ν′=(GM/r+4πGr²Π)/(r A), (h+ln q/4)′=−ν′ with radial primes. Let d denote inward g proper depth and a_s>0 the finite surface acceleration. Near vacuum h+ln q/4≈a_s d. For a differentiable polytropic expansion P≈κρ^Γ, Γ>1, the two terms start as κΓρ^(Γ−1)/(Γ−1) and ρ/(16K).

* For 1<Γ<2 the density falls as d^b with b=1/(Γ−1). Set f=ln q/4. The physical scalar curvature is exp(−2f)[R_g−6□_g f−6(∂f)²]. For 3/2<Γ<2 its leading term −3ρ_{,dd}/(8K) diverges as d^(b−2), although the metric and first derivatives match and the singularity is integrable. For Γ≤3/2 this term is bounded.
* At Γ=2 the inward slope of ρ is a_s/(2κ+1/(16K)). For Γ>2 it is 16K a_s. Either produces a first derivative jump in γ against an empty exterior.
* A nonzero density discontinuity to vacuum at P=0 jumps q and leaves Π=ρ²/(32K)>0. A layer or a revised boundary model is needed.

This mechanism resembles [the stellar surface problem of Palatini models](https://arxiv.org/abs/gr-qc/0703132). The derivation here uses this particular auxiliary law. Extending the ideal barotrope to arbitrarily small depth is decisive. Matching onto a sufficiently smooth atmosphere with Γ<3/2 near zero can remove the divergence. For Γ=5/3, cutting off the extrapolation at depth d_min makes the last resolved contribution scale as d_min^(−1/2). No measured bound follows without the material surface and a validity scale.

## Integration and nuclear controls

The [protocol](plan.md) fixes the cold polytropes. Use h=ln[(ρ+P)/(m_n n)] as integration variable, evolving r² and GM/r from a regular center series to h=0. Compare two DOP853 runs with smaller initial offset, tolerances and maximum steps. All 16 comparisons of R, GM, GM/R and central redshift agree within 10⁻⁸ relative. Redshift to infinity is exp(h_c+f_c)/√A_surface−1. For central n=.16 fm⁻³ and K=1000 MeV/fm³ the results are

| Γ | R km | GM km | central redshift | Rγ at h=10⁻⁵,10⁻⁷,10⁻⁹ in km⁻² |
|---|---:|---:|---:|---|
|4/3|30.736|.68013|.10104|−6.24×10⁻⁹, −6.23×10⁻¹¹, −6.23×10⁻¹³|
|5/3|14.955|.52285|.08978|−.00913, −.09253, −.92660|

Agreement of bulk observables can mask a failing material surface. These illustrative equilibria have no assigned measurement errors or radial stability guarantee.

At fixed n_g the first-order shifts are ΔE=t²/(32K) and ΔΠ=[2t(ρ+P)(1−3s)−t²]/(32K), evaluated at the unperturbed density. For dust the correction is degenerate with an independent repulsive n² interaction. Carry over [LAW-0238 nuclear inputs](../../LAW-0238/nuclear/README.md) and the [Gandolfi, Carlson and Reddy fits, Eq. 3 and Table I](https://arxiv.org/pdf/1101.1921#page=3), ρ/n=m_n+a x^α+b x^β, x=n/n₀, n₀=.16 fm⁻³, with pressure from n² d(ρ/n)/dn. Solve n q^(3/4)=n_g before comparing stresses. For |ΔΠ|/P=.01 the highest crossings found by log-grid bracketing over K=10² through 10⁷ MeV/fm³ are

| (a,α,b,β), energies in MeV | n_g=n₀ | n_g=2n₀ |
|---|---:|---:|
|12.7,.49,1.78,2.26|39190.5|20417.7|
|13.4,.514,5.62,2.436|15574.3|1482.88|

The second fit at 2n₀ also crosses near 135.61 and 199.87. Pressure changes sign relative to the reference shift as K varies. The one-percent target is an imposed tolerance. The fits illustrate interaction uncertainty in pure neutron matter. Neither a full crust, beta equilibrium nor a refit of nuclear contacts is included. The density comparison concerns the gravitational source at fixed Einstein volume. Local material pressure measurements at fixed physical density would answer a different question.

Durations and lengths use prescribed metric proper standards, m_n, ℏc and M. No order-count reconstruction or discrimination against a fundamental metric follows. Run `bash replay.sh` with the parent dependencies. The auxiliary checks include seven Z3 exclusions and two satisfiable controls. The repair adds three exclusions. Calculus, kernel positivity and continuum arguments are given in prose.
