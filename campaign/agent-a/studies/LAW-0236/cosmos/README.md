# The quartic interaction changes both radiation sign tests

[Plan](plan.md) · [ADM action](quartic.py) · [Primary log](quartic.log) · [Follow-up](extra.md) · [Symbolic and numerical checks](compare.py) · [Results](compare.log)

**At the old reference loading E/p=10.36560 the k=4 model already fails the high-frequency scalar test.** The visible curvature drops from 1.13771 to .77159. Neither the original stability bounds nor its allowed curvature envelope can be assigned to the quartic model. The failure on this one history leaves the global quartic envelope undetermined.

## Same inputs, different constrained actions

Follow the first [LAW-0233 mixture](../../LAW-0233/certificate.md) with the same conserved amounts, p=.0086543123993, hub proper time and m=1. Use the [quartic expansion equations](../../LAW-0235/deform/README.md) for the background. Here κ is the link parameter k in that study, k below means comoving wave number, and q=k/B. The code adapts the background solver and [LAW-0233 scalar reduction](../../LAW-0233/scalar.md). This is a modification of that implementation with shared assumptions.

In the hub spatially flat gauge, let B be the hub scale, a=yB the leaf scale, h=1+α₀ and N=n(1+α) their lapses, and ξ the difference of longitudinal shifts. Let l=a exp(P+d) be the longitudinal leaf scale. The extra Lagrangian density divided by pκ is

    (B−a exp P)² [N l+h B−√((h l+N B)²−(ξ B l)²)].

The two transverse factors come from det(S−I). In the remaining time/longitudinal block use det(S−I)=det S+1−tr S and the positive square root. In real Fourier modes the shift square gives (b−b₀)²/k² with the old shift-divergence variables. Write X=B−a. The quadratic addition divided by pκ is

    −X²a(α₀−nα)(3P+d)
    +(1−n)[Xa²(3P²+2Pd)−X²a(3P²+2Pd+d²)/2]
    +X²aB²(b−b₀)²/[2(1+n/y)k²].

SymPy checks the expansion. An initial test wrote 1+ny for 1+n/y in the independent comparison and failed. Substitution of y=a/B in the square root resolves it without changing the ADM code. The action keeps the original independent radiation phases. Eliminate all six lapse and shift variables, check the velocity degeneracies, integrate by parts at fixed comoving k, and eliminate the two residual auxiliary scalars. With K,M,O in the parent convention, compare λ_min(K) for long waves and the smallest eigenvalue of K⁻¹[sym(Ṁ)−O]/q² for short waves with positive K. The latter is an instantaneous restoring ratio. Only in the principal limit with vanishing normalized skew term does it directly give a squared speed.

## Numerical comparisons

| E/p | Test | κ=0 | κ=4 |
|---:|---|---:|---:|
| 10.36560 | Short wave | .02337850 | −.06121724 |
| 802 | Long wave | positive | negative |
| 804 | Long wave | negative | negative |
| 2644 | Short wave | 6.442×10⁻⁷ | −.01764354 |
| 2646 | Short wave | −9.158×10⁻⁷ | −.01764043 |

Primary log columns are E/p, κ, q, H, C_L and either the two lowest kinetic eigenvalues or the smallest restoring ratio and spectral radius of K⁻¹(M−Mᵀ)/q. All primary signs agree at q=.001 and .0001 or 10⁴ and 10⁵, with the higher short wave number shown above. The old peak as a positive short-wave control fails for κ=4.

In an exploratory κ=4 scan the short-wave sign changes between 3.0179443359375 and 3.01806640625 at both resolutions. C_L there is about .83752. The long-wave criterion changes sign in [645.40625,645.421875] at q=.0001 and [645.421875,645.4375] at q=.001. At the common endpoint the signs **disagree**, retained in the log. The pole in this chart is wave-number dependent. The low-q result concerns inertia and does not prove a growing solution. These are numerical brackets from a sampled history, without certified continuity, first-crossing or uniqueness claims. Endpoints repeat at 95 and 110 decimal digits with centered log steps 10⁻²⁰ and 10⁻²³.

As an additional check, freeze the fully differentiated equations after forming K, K̇, M, Ṁ and O. At E/p=10.36560 the largest real part of the roots of

    det[K λ²+(K̇+M−Mᵀ) λ+Ṁ−O]=0

divided by q is .25020 at q=10, .24637 at 100 and .24742 at 10⁵ for κ=4. This is consistent with √.06121724. In the original model the corresponding real part divided by q falls approximately as 1/q. The frozen log gives Re λ/q, |Im λ|/q (tiny values under 10⁻⁴⁵ rounded to zero), and Re λ/H. It supplies no global time transfer or physical short-wave cutoff. All tests assume metric time, length and an expanding homogeneous solution. A fundamental metric with the same records remains possible.

Run bash replay.sh in the parent environment.
