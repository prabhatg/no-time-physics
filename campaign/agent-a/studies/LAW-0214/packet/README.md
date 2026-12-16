# Is the reduced fourth-order model bounded below?

[Plan](plan.md) · [Lean](Bound.lean) · [Arb and Z3](sharp.log) · [Numerical extension](mesh.md) · [Matrices](mesh.log) · [Replay](replay.sh)

**Yes for the 91-group direct line, under the specified reduction.** The supremum of induced fourth-order attraction on packets whose entire support goes to high momentum tends to **.863606322516** in free-energy units. This is sharp over all angular modes. Thus there is no runaway to minus infinity even in the massive model. The global supremum allowing finite momenta could differ. The decisive operator passage below is analytical, using three Lean lemmas and Arb for the constants. No bound on an independent irreducible fourth-order interaction is implied.

## Operators and inputs

Use the [91-group line](../../LAW-0213/late.md) h(Q)=1/[η+∫t/(t+Q)dν] with positive weight of total 1−η, η=.01. Thus 1≤h≤W=1/η and h increases to W. Take the [instantaneous singlet, equal masses, ζ=4](../../LAW-0212/matching.md). E_p=√(p²+m²) with p a magnitude, Q=|p−q|² for vectors, u=(E_q−E_p)/√Q, and F the transverse contraction. In momentum measure d³q/(2π)³ use kernels

    A=4πα h(Q) F/(2√(E_p E_q) Q),  B=A/(1+4u²),
    G=(A−B)E_p/(E_q−E_p),    G+G*=B−A.
    T=B−[(A+B)G+G*(A+B)]/2.

Use centered transfer principal values. T is the attraction through fourth order with the original irreducible kernel set to zero. The energy form is 2⟨√E ψ,(1−T)√E ψ⟩. The positive tree kernels are symmetric. G is bounded by the [dyadic odd-kernel argument](../../LAW-0212/hard.md), which requires only the stated monotone radial bound and smooth spin factors. Momentum, background time evolution and mass scales are supplied. Record-equivalent fundamental metrics remain possible.

## Homogeneous maximum

First set m=0 and h=W throughout. Denote these operators with a subscript ∞. They commute with rotations and translations in log radius after mapping f to p^(3/2)f. In each spherical harmonic degree, rotation invariance gives a scalar on the angular component since that representation occurs once on the sphere. Fourier transformation in log radius gives scalar multipliers on that degree. This includes the bounded principal value operator, since a dilation rescales the removed ball and the same limit is taken. Thus G∞ commutes with A∞+B∞.

Write a,b for the two [angular integrals](../../LAW-0212/hard.md) for ζ=0,4. The positive kernel Schur rows with weight p^(−3/2) are constant multiples a,b of the weight. Their norm bounds apply to arbitrary packets. [UV.induce](Bound.lean) applied to the realification gives

    ⟨f,T∞f⟩=⟨f,B∞f⟩+(‖A∞f‖²−‖B∞f‖²)/2.

Since b<1, Cauchy–Schwarz followed by maximizing y−y²/2 on [0,b] gives an upper bound τ=b+(a²−b²)/2 for unit packets ([UV.upper](Bound.lean)). Normalized p^(−3/2) packets on log intervals of length L have tree expectations tending to both a and b by dominated convergence with overlap (1−|log(q/p)|/L)₊. Norm saturation follows by Cauchy–Schwarz. This proves sharpness.

## A uniform transfer to the massive model

Let P_N select p≥2^N. We claim ‖P_N(T−T∞)P_N‖→0. Strong convergence of dilates alone would not suffice.

1. Block in dyadic annuli [2^j,2^(j+1)). For |j−k|≥3, p and q are separated. The A,B kernel bound is C/(√(pq) max(p,q)²). For G use |A−B|≤4u²A and E_p|E_q−E_p|/Q≤(p+q)/√Q, so the same far bound holds. Multiplying by the square roots of both shell volumes gives block norm ≤C' 2^(−|j−k|). All three operators and their homogeneous limits can thus be truncated in block bandwidth with uniformly small operator error by summing the diagonal norms. The same holds for their products by boundedness.
2. For each fixed offset rescale neighboring blocks to fixed annuli as j→∞. A,B blocks converge **in norm** to compact homogeneous blocks. Removing a transfer ball of radius δ in scaled variables costs O(δ) in Schur norm uniformly from the locally integrable inverse-square bound. Outside the ball the kernels converge in Hilbert–Schmidt norm by domination. A bounded shift in the annulus index only changes the constants.
3. Rescaled G blocks converge strongly. On smooth inputs vanishing near the edges of their annulus, multiply the leading singular term by the input at the output point, extending the input smoothly by zero. On a small centered ball it is an odd angular function times h(2^(2j)Q)/Q^(3/2), hence integrates to zero. The remaining kernel times input is O(1/Q) uniformly by Taylor expansion away from zero momentum. Domination gives L² convergence on the output annulus. Density and uniform boundedness finish the proof. The identity for G+G* and step 2 give strong convergence of adjoints as well.
4. At fixed bandwidth each product block in G*(A+B) converges in norm by steps 2–3. Indeed uniformly bounded strongly convergent operators converge uniformly on the compact image of the unit ball under the limiting tree block, by a finite net. The adjoint gives the other product. Only finitely many offsets enter, so the supremum of the errors over j≥N tends to zero. Remove the bandwidth truncation by step 1. This argument also works for a modified line with the low-momentum transfer part removed at a fixed cutoff.

Consequently the limiting high-support supremum is τ, with the reverse inequality given by dilating the homogeneous packets. If τ<1, choose N such that the high-support bound is 1−c with c>0. For l,h the low and high norms of √E ψ and K=‖T‖, the cross attraction is at most 2Klh. Completing the square ([UV.lower](Bound.lean)) bounds the energy below by −2(K+K²/c)√(2^(2N)+m²)‖ψ‖². This is an existence bound without an effective N. For τ>1, dilated broad packets give a negative form with the physical norm tending to zero, hence unbounded energy below. The equality case stays open.

**Arb** in [sharp.py](sharp.py) recomputes the parent angular primitives. At .01, (a,b,τ)=(.97584006,.52560440,.86360632). The .008 response control gives τ=1.18513350. Writing x=ηb, y=η²(a²−b²)/2, the critical fraction (x+√(x²+4y))/2 is .00900820161012 in the b<1 range. These controls do not refit gravity.

**Z3 rival.** Append a finite block A=diag(.9,0), B=diag(.5,0), G=diag(−.2,0) plus a skew matrix with upper entry −d. The tree caps and UV packets are unchanged. T has diagonal (.78,0) and off-diagonal .7d. At d=0 there is no excess, at d=1 the vector (2,1) gives a Rayleigh ratio above one. The extra block is a rival to inference from tree norms and the symmetric generator identity alone. It does not obey the specific momentum-kernel prescription.

## Finite window probe

**Numerical** [mesh.py](mesh.py) projects radial log packets onto constant bins. In the unitary log representation the tree matrix density is α√(v_p v_q)/(4π) times the integral of h F over log Q from 2 log|p−q| to 2 log(p+q). For B divide the integrand by 1+4u². For G retain its skew part from (A−B)(E_p+E_q)/(2(E_q−E_p)) and reconstruct the symmetric part exactly. Set the diagonal skew part to zero. Freeze the log center of each pair of bins and integrate the separation against the triangular overlap, splitting at the triangle peak. The angular and separation rules use Gauss–Legendre nodes. The direct line is interpolated from rapidity integrals with t=4M²cosh²H at rounded tower parameters. The constant W line is the high-momentum control.

| Log upper momentum, lower −8 | Largest tree ratio | Largest matched ratio |
|---:|---:|---:|
| 8 | .88607 | .77409 |
| 16 | .94914 | .83542 |
| 24 | .96304 | .84926 |

These use Δ=.0625, orders 4 and 30. At the last endpoint Δ=.125 with orders 5 and 36 gives .84883, shifting to .84924 with the intermediate-state window padded by eight log units on each side. The model includes momenta far above M_P. The residual in the [log](mesh.log) checks the parent finite-packet identity within each matrix only. No continuum error certificate or physical high-energy prediction follows from this table.

Replay using bash replay.sh with the parent Lean, Mathlib and Python environment.
