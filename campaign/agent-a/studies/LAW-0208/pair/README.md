# Massive screened exchange and the production subtraction

The independent massless threshold study requested in the review of PR #450 is in [ps/README.md](ps/README.md). Run `bash replay.sh` here to verify both. The two photon hypotheses are physically distinct. Neither removes the earlier width floor or coupling-budget exclusion for the massive line.

## Which kernel enters the moving pair?

**Analytical, with certified algebra and finite evaluations.** The SHA-frozen inputs reproduce LAW-0207 density/bright.py, the finite model, and the two prior contact calibrations in commonpair/transfer.log. Use the optimized diluted three-family case. Put G(Q)=1/(Q+1/4)+1/[16(Q+1)], δ=16/17, q=4π/137.036, Z=16π²/q and Q the spacelike momentum squared. For the matched screening normalization

    T(Q) = ∫ J(t) dt/(t+Q)
    1/D(Q) = 1/G(Q) − δ Q + δ Q T(Q)/Z.

The first two terms equal δ[5/4−k+(k−1)(k−1/4)/(Q+k)] with k=65/68. This function increases from 16/65, and QT also increases for positive J. Consequently D has a finite positive contact at infinity given by 1/{δ[5/4−k+∫J/Z]}. The clipped heavy rows are J=[(S−2D_f)b³+6D_f b]/3 with b=√(1−a/t), a the squared threshold and S,D_f the row multiplicities in cuts.py. Substituting b reduces the integral to differences of moments ∫y²ʲ/(h²−y²)dy at h=1 and h=√(1+a/Q), j=1,2. For each light group J=2nr b, with multiplicity n and squared charge r. The light integrals in QT may use b=1 down to zero with summed error at most 16a[1+log(2/a)] since 1−b≤a/t, tops <2 and Q/(t+Q)≤1. screen.py adds this radius explicitly. The light mass interval is inherited from bright.log. The multiplier is independently bracketed by the stress budget.

**Certified.** D(∞)=3.25299186388510 to shown precision. D/G at Q=.25,1,4,16 is 1.90303, 4.45209, 14.05558, 51.21616. Both leg virtualities of the LAW-0207 symmetrized singlet exchange use this screened D, including D(0)=65/16 on the diagonal. No extra vacuum insertion is counted. Elementary mass is supplied on shell. This is a test of that projected interaction, with no derivation of its off-shell extension.

## Source sensitivity

**Analytical, with certified primitives.** For e=√s/2 and r=√(e²−1) the singlet two-body elastic cut is

    Im H(s) = q (2−1/e²) e r/(4π) ∫₀¹ D(4r²t) dt.

It grows as q D(∞) s/(8π). Therefore the once-subtracted production function at fixed s grows as q D(∞) s log U/(8π²) with upper invariant cut U. The static normalization alone does not determine the necessary additional slope. The primary matching convention is the real part s/π PV∫₄ᵁ Im H(x) dx/[x(x−s)] at U=20. Write b=√(1−4/s), B=√(1−4/U), Q(u)=4u²/(1−u²), F(u)=u+(1+b²)log|(u−b)/(u+b)|/(2b). Changing variables to u=√(1−4/x) and integrating by parts yields

    Re H = q/(8π²) ∫₀ᴮ D(Q(u)) Q′(u) [F(B)−F(u)] du.

Acb integrates away from u=0,b. The omitted intervals within ε=10⁻²² have combined effect <10⁻¹⁴ including the light approximation. Indeed D≤65/16, Q′<620, b>.0049, B−b>.01, B<.944 and the logarithm prefactor <103. The logarithmic singularity integrates to ε(1−log ε) per side. The uniform propagator error is bounded by (65/16)²δ times the light error divided by Z. For |h|>8 the atanh series after ten terms has tail smaller than |b²/h²|¹¹. Rounded enclosures are in h*.log in 10⁻¹³ ticks.

The source adds this H times the bare amplitude to the normalized radial mixing correction of pair.decomposition. The bare control drops both. The local control adds q s/(16π²). The full control uses the inherited infinite-cut tree triangle and unit bubble, while tree20 uses the tree exchange with matching cut 20 and no bubble.

## Transfer

**Certified for finite matrices.** For source y and Hamiltonian H the cost is yᵀ[(H−E)⁻¹+(H+E)⁻¹]y and d is its derivative in E². Double precision proposes brackets and congruences. Arb verifies strict diagonal dominance after congruence, pole brackets and derivatives. Lean covers elementary integer identities only. Z3 and exact symbolic checks precede scoring. For matched sources the linear exchange and derivative agree with rest to 10⁻⁹ by the imposed shell normalization. The higher-order shell invariant B(P)−B(0) retains trace −.00433620 at P=8, incompatible with exact boost closure of this projection. No crossed or full second-order vertex correction has been supplied.

Each rest row lists cost, mass, gap ratio to the target and d in paired 10⁻⁹ ticks followed by the 1% flag. Moving scores list energy, gap ratio S relative to the actual rest pole boosted ideally, and residue ratio R=d_rest/d_moving, followed by both flags. Threshold is √(4+P²). The old contact uses the prior q calibration, high keeps the earlier strong coupling calibration, fit resets only at rest. Selected shallow 1.99 results at 10 radial and 26 angular nodes follow.

| action | fixed old gap/target | refit S at 8 | refit R at 8 |
|---|---:|---:|---:|
| tree20 | .64435 | 1.000068 | 1.000019 |
| screened cut20 | 1.81292 | 1.020283 | 1.008839 |
| screened cut36 | 8.89721 | 1.057841 | 1.025577 |
| screened local | 2.41164 | 1.024584 | 1.010792 |
| screened bare | 2.87946 | 1.634296 | 1.254005 |

At P=5,6 the matched cut20 shallow S already fails at 1.017452, 1.018778. The deep fit at 8 passes at 1.001750 and 1.000374. Coarsening to 6×14 shifts the shallow cut20 fit to 1.026843 and 1.010809, changing the residue decision. Neither continuum convergence nor a unique source is established. No discrete two-vector width is assigned to the screened continuum. Both duration and distance here depend on background energy and momentum, consistent with a fundamental metric.
