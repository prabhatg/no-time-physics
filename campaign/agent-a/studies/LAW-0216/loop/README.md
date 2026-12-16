# Averaging positive links still fails the spectral test

[Forecast](plan.md) · [Lean](Strip.lean) · [Acb pole certificates](cut.log) · [Numerical loop](loop.log) · [Replay](replay.sh)

**Result.** A positive mixture of ordinary link kernels gives the wrong spectral sign at every finite upper spacing tested. The mixed nonforward two-photon loop approaches its continuum control as the spacings shrink. This numerical convergence does not establish positive energy. The momentum arguments and the physical clock at rest use the supplied Minkowski background. A metric giving the same records remains possible.

## Prescription

Use the independently marked Poisson experiment in [the new protocol](../local-plan.md), with a=ε/2. Put q=Q√(24/π) ε², α=r²/ε², b=1/4. Then α has density 2α/(1−b²) on [b,1]. For U half Gaussian with density 2 exp(−U²)/√π on U>0 and Y independent unit exponential, write

    F̄(q)=E[exp(−qαU/(4Y))]=E[z K₁(z)],     z=√(qαU).

The second equality follows by integrating Y, initially for positive q, then continuing on the principal sheet as in [LAW-0215](../../LAW-0215/links.md). Use fresh marks at different receivers in the retarded chain. The mean line has F̄ **inside** the resolvent. No analogous factorization of the quantum loop average over fluctuating backgrounds is assumed.

Keep the [previous scalar-loop action and conventions](../../LAW-0215/loop.md). For the 91-group induced charge law ν of total weight .99 and the direct Maxwell term η=.01, set

    X_t(Q)=t/(Q+t F̄(q)),     D(Q)=1/[Q(η+∫X_t(Q)dν)].

The scalar inverse test uses the distinct positive stress law μ in place of ν. The probe charges, contact terms, regulator subtraction, mass units and Ward contractions are unchanged. This is an averaged effective-line test. A microscopic action generating both the marked order and the interacting charge line remains absent.

## The spectral sign

**Analytical and Lean.** On the upper lip Q=−s+i0, s>0, write F̄=u+iv. For small positive s every finite ε>0 gives v<0. In the Bessel series the leading imaginary part is −πs√(24/π)ε² E[α]/(4√π) and the remainder is O(s²). This also works for an arbitrary probability law supported on bounded nonnegative r with positive probability of r>0, replacing ε² E[α] by E[r²]. The first imaginary part of X_t is then strictly positive for every t>0. More explicitly,

    Im X_t = −t²v / [(tu−s)²+(tv)²].

[Strip.wrongSign](Strip.lean) proves the strict integrated inequality for any positive measure with nonzero mass away from zero and integrable channel. The continuous denominator has positive minimum on compact mass support at fixed s. Writing η+∫X_t dν=A+iB, [Strip.dressed](Strip.lean) gives Im D=B/[s(A²+B²)]>0. Both upper-lip signs contradict a nonnegative Stieltjes measure, which would have nonpositive imaginary part throughout the upper half-plane. A direct real Maxwell addition cannot reverse the sign. This test concerns the unsubtracted candidate D before auxiliary regulator subtraction. If other singularities obstruct continuation from positive Q, that already precludes the required global Stieltjes representation. At ε=0 the sign argument no longer applies.

**Certified Acb with analytical series bound.** [cut.py](cut.py) adapts the [earlier expansion and contraction test](../../LAW-0215/cut/README.md). In term j, replace c_j by c_j M_j and b_j by b_j+M′_j/M_j where

    M_j = 2(1−b^(j+2))/[(1−b²)(j+2)].

The added log shift lies in [log b,0]. The original two-step ratio bound still applies since M_j decreases. For |q|≤32 and |log q|<16, the majorants 30j and 30j² for the coefficient brackets of F̄ and its derivative allow twice the first two omitted majorants starting at j=80. At t=1 put m=√(24/π)ε². To enclose a simple root of q+mF̄(q)=0, choose a Newton center c and fixed approximate inverse derivative A. For radius R=10⁻³⁰ the test bounds |A(c+mF̄(c))|+R sup |1−A(1+mF̄′)| strictly below R. The derivative bound on the enclosing box implies contraction on the disc. Report Q=q/m and ω=i√Q at zero spatial momentum in tower units.

| ε | Im X₁ at Q=−1+.01i | One upper-half-plane pole Q | Im ω |
|---:|---:|---:|---:|
| 1 | 1.46246 | −.878693+.557896i | .284735 |
| 1/2 | 3.47186 | −1.101097+.234191i | .110972 |
| 1/4 | 7.98982 | −1.059505+.058295i | .028307 |

With convention exp(−iωτ) the indicated rest roots correspond to growth under this continuation. The test proves existence for the t=1 channel. It does not count all poles or assert the same pole after continuous mass averaging.

## What the subthreshold loop does establish

**Analytical and Lean.** For Re q≥0, |F̄|≤1 from the exponential representation. In the previous shifted Euclidean formula the photon arguments Q have real parts bounded below by .5²−λ², since the spatial transfer is orthogonal to the imaginary shift. At fixed transfer squared 0 or .25 and .25≤λ≤.32 this floor is ≥.1476. All charged thresholds and tops obey t≤.126281. Consequently Re(Q+t F̄)>0, Re X_t≥0 and Re(η+∫X_t dν)≥η>0. [Strip.charged and regular](Strip.lean) prove the real inequalities for a positive integral. Integrability follows by the uniform separation on compact support. The matter denominators retain their positive real parts by the [previous contour calculation](../../LAW-0215/loop.md). This excludes extra dressed singularities between the two tested shifts, without inferring a physical scattering contour.

**Numerical.** [loop.py](loop.py) reuses the scalar tensor contraction and charge quadrature. It implements the scale integral analytically. At |q|≤16 the logarithmic series uses 40 terms. Outside that region, at all nodes |arg q|<π/4, rotate the Bessel argument to the positive real ray and truncate at 48. The density of V=αU at x>0 is

    4/[√π(1−b²)] [exp(−x²)−b exp(−x²/b²)−√π x (erfc(x)−erfc(x/b))].

This follows by integrating exp(−x²/α²) in α. On the rotated contour evaluate that density at x=z²/q and integrate against 2z²K₁(z) dz/q. The allowed rotation sector keeps the Gaussian damped. The coefficient below multiplies e_A²e_B²/(16π²) for two artificial unit-mass probes, with both photon orderings, triangles and double contact. The discrete spacings label the upper cutoff of a continuous mixture.

| Transfer squared | Maxwell | Continuum | ε=1 | ε=1/2 | ε=1/4 |
|---:|---:|---:|---:|---:|---:|
| 0 | 33.711206 | 111506.683 | 110010.330 | 110825.687 | 111242.229 |
| .25 | 32.936158 | 113329.121 | 111835.949 | 112647.125 | 113063.635 |

At nonzero transfer the differences from continuum are −1.318%, −.602% and −.234%. Orders 26 and 36 and the two shifts agree at displayed precision. The common quadrature truncations have no rigorous error bound. These large subthreshold coefficients give no new bound-state pole, physical cross section or measured mass ratio. The instantaneous reduction and its omitted irreducible interaction remain distinct.

Run bash replay.sh in the parent Python and Lean environment. All four Lean results in Strip.lean use Mathlib v4.19.0. The special-function derivation, physical interpretation and contour geometry are analytical.
