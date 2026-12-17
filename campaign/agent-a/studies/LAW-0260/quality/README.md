# Can the quantum threshold preserve both ends of the roll?

[Protocol](plan.md) · [Lighter branch](light.md) · [Further challenge](extra.md) · [Lean](Quality.lean) · [Checks](test.py) · [Log](test.log)

**At fixed subtraction scale, one vacuum constant fails.** Four local coefficients suffice in a particular one-loop truncation. They require matching. No protection follows from the anomaly. This independent attack within Agent A uses the previous pivot normalization before release refitting, in GeV. Interpret all results as conditional. No experimental likelihood, elapsed time or length is inferred.

## Two different subtractions

Use canonical X,Y and Φ=X+iY, z=|Φ/f|², f²=M mₚ. Take the universal metric factor A=exp(βY/M), β=1/√6 for matter including the carriers, with the inflaton potential in Einstein units. Write ε=βf/M, V₀=G⁴, and m_Q=Φ y(η+z) in Jordan units. Hold ℓ=yη≈9.907×10⁻¹³ for both branches. With L=2Σℓ≈1.981×10⁻¹⁵ GeV³ and Σ=.001 GeV³ this reproduces the magnitude of the previous longitudinal slope. A real right rotation with determinant one preserves the constant-background singular values and phase of the determinant. Hence the following threshold survives the proposed flavor mechanism.

For two Dirac triplets define u=z[(η+z)/(1+η)]², m=|m_Q(f)|, D=24m⁴/(64π²). The [one-loop determinant convention](https://arxiv.org/abs/1709.02397) at μ_J=m gives

    W_E=A⁴ W_J,    W_J=c−D u²(ln u−3/2).

This computes the perturbative vacuum component only. Confinement requires separate matching when m_Q is small. A common field-independent Jordan subtraction c includes constant matter vacuum pieces. An Einstein constant can tune total energy but cannot cancel the Y slope. At the origin require |c|<.01 L M/(4β)≈29.54 GeV⁴ for a transverse tilt below 1%. At f the residual torque is 4ε(c+3D/2). With aligned angular stiffness 2χ and χ=(.0755 GeV)⁴ impose |c+3D/2|<2χ·10⁻¹⁰/(4ε)≈6.41×10⁻⁶ GeV⁴ by the linearized strong-CP screen. This is a small-angle test, not a linear prediction when the torque is huge. Even allowing independent radial retuning at f, the two intervals for c are disjoint. An independent Y counterterm or bare phase carries a further cost.

| Carrier mass | D in GeV⁴ | Cold-tuned residual / pivot allowance | Pivot-tuned residual / cold allowance |
|---|---:|---:|---:|
| 1.512 PeV | 1.983×10²³ | 1.007×10²² | 4.640×10²⁸ |
| 6 TeV | 4.924×10¹³ | 2.500×10¹² | 1.152×10¹⁹ |

Ratios use exact cancellation at one endpoint. The conflict is scheme-specific. Choosing μ to cancel the vacuum at f changes the u² coefficient and leaves a radial derivative. A fixed μ_E=m with the same numerical coefficients gives an additional −2D A⁴u² ln A. Even if the mapped vacuum piece vanishes at f, this extra term violates the cold allowance by 3.84×10¹⁸ at 6 TeV. Using μ_E=Aμ_J or matching the compensating finite term restores the displayed Jordan result. These choices illustrate [quantum frame matching](https://arxiv.org/abs/1812.08187). A passive change of variables with matching cannot generate an observable difference.

## Explicit finite escape

Choose c=0 after constant matter subtraction and add D u²[P₃(u)−3/2] to W_J, where P₃=(u−1)−(u−1)²/2+(u−1)³/3. This fixes coefficients of u² through u⁵. The remainder W=D u²h with h=P₃−ln u starts at fourth order about u=1 and at r⁴ ln r near zero. Thus both endpoint values, slopes and masses are undisturbed. At f it starts as 4Dp⁴(σ/f)⁴, σ=r−f and p=1+2/(1+η). Relative to the tree quartic that is **+.16267** or **+4.039×10⁻¹¹** for the two rows. This is a zero-momentum vertex in fixed canonical coordinates. Matching P₅=P₃−(u−1)⁴/4+(u−1)⁵/5 erases that shift while keeping both endpoints. The quartic distinguishes the choices.

Check the whole positive real ray for the P₃ continuation. Set q=b f²/(4M²)≈1.69×10⁻²¹, F=1−qz−(1−q)z², d=D/V₀ and t=−(F²)′ with prime d/dz. Here d<.035. Since uh′(u)=(u−1)³,

    W′/V₀=d u u′ [2h+(u−1)³].

For 0<u≤1 the integral remainder gives 0≤h≤(1−u)⁴/(4u). Also h≤−ln u≤1/√u by maximizing −√u ln u. For z≤1/3 we have t≥q+2z. Using u′≤3(z+η)² gives W′/V₀≤6d√z(z+η)³. This is ≤48dη³<q below η, and ≤48dz<t above η. For 1/3≤z<1, t≥1−z, u′≤3 and 1−u≤3(1−z), giving W′/V₀≤9d(1−z)/2<t. Beyond one both derivatives are positive. There is no added radial extremum in this truncation. On 0<z<1, W≤6D z^(3/2)(1−z) using the log bound below 1/2 and integral bound above. With t≥3z(1−z), the transverse force from A⁴W relative to the tree radial force is ≤4εd. This compares local forces. It does not propagate the accumulated deflection or include chiral matter.

A further local stress test contracts the induced quartic twice. At μ=mI use the finite radial tadpole I=−mI²/(16π²). The vacuum contribution 12D(p/f)⁴I² is 9.81 or 2.43×10⁻⁹ GeV⁴ respectively, giving 1.53×10⁶ or .000380 of the cold allowance. The P₅ choice removes this graph. This is an isolated subtraction-dependent estimate. In particular mI=9020 GeV exceeds 6000 GeV, so replacing the momentum-dependent fermion vertex by its local limit in that row is uncontrolled.

## Why the slope remains unprotected

The cubic Φ²Φ* carries the same internal charge as Φ, even for a discrete phase. A single holomorphic monomial with winding one must be linear, excluding a pure cubic solution with this winding. Noncanonical kinetic terms, additional fields and collective symmetry breaking lie outside that argument. A CP reflection taking Y to −Y at fixed matter trace forbids the assumed linear readout. Phase alignment between copies is still input.

For per-component variance w the Cartesian contraction gives δη=4w/f². The quartic part of V₀F² gives |δm²|=16[2(1−q)−q²]V₀w/f⁴. Using w=(G/4π)² gives δη/η=26.974 or .1071, and |δm²|/(bV₀/M²)=3.16×10¹³ for either branch. With γ=2πz the down row acquires mean rotation 4πw/f² and the carrier row's linear coefficient rotates by 8πw/f² at first order, so even the common row rotation requires matching. This expansion at fixed η need not converge rapidly when δη dominates.

Power sensitivity is a diagnostic. In mass-independent subtraction the local inflaton tadpole with unit log magnitude uses |w|=(bV₀/M²)/(16π²), yielding a tiny 2.26×10⁻¹³ fractional curvature change. This is a formal UV estimate at a tachyonic point, with no infrared stability assumed. An independent scalar of mass squared m_S²+λr² instead gives δm²=−λm_S²/(16π²) at μ=m_S by the same determinant. At 1 TeV the 1% gate demands |λ|<2.72×10⁻²⁰ without retuning. This scalar is a control, not required matter. No matching of mixed gauge, Higgs, gravity or strong thresholds has been shown.

Lean checks the algebraic implications including the endpoint contradiction and derivative comparisons. The log estimates and physical identifications above are analytical. Z3 checks finite alternatives and Arb bounds numerical coefficients for the declared inputs. Replay with bash quality/replay.sh or add --skip-lean.

## Exploratory extension after #557

The earlier shell ratio 26.97 corresponds to a residual about 3.7% of the correction. Under this prescription the slope is tuned. An actual 1% accuracy on the residual would need control at .037% of that correction. For fixed G, ℓ, f and Σ the ratio scales as 4w[m/(fℓ)−1]/f². The radial quality ratio scales as (3m−2ℓf)⁴ at fixed radial mass. The two diagnostics reach unity near 56.04 TeV and 42.98 TeV respectively. At 30 TeV the ratios are .535 and .237. At 60 TeV they are 1.071 and 3.80. The last rows of the log include all seven thresholds. These are matched-input responses, independent of the release and chiral refits. With unequal masses each threshold contributes its own one-triplet determinant with half the multiplicity and separate logarithm. At fixed ℓ the perturbative endpoint force from A⁴W is distinct from the longitudinal slope Σℓ, whose condensate itself can change with the threshold. Neither diagnostic is an experimental exclusion.
