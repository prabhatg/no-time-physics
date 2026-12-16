# What can a corrected source actually repair?

**Certified on a finite projection.** The first-order shallow gap error at P=2 grows from +.025717 to +.034579 when the charged lines and separated threshold both include recoil, Pauli blocking and the instantaneous constraint. Using only positive-energy recoil gives −.022505. A derivative contact chosen after scoring can hide the problem at 1% precision. A stronger test separates changes of the source from changes of propagation. **All 30 tested radial shells have a discrepancy that no regular first-order change to the source alone can remove.** This last exclusion requires the whole response as a function of energy. It does not follow from two measured poles alone.

[Forecast](plan.md) · [Lean](Source.lean) · [Z3 and symbolic algebra](algebra.py) · [Charged loop](sea.py) · [Pair](pair.py) · [Derivative rival](rival.py) · [Inverse source test](shell.py)

## Action and reduction

**Analytical assumptions.** Use the Coulomb-gauge pole action of LAW-0203 [recoil](../../LAW-0203/recoil/sea.md) and [memory](../../LAW-0203/memory/README.md), now at zero pitch and to first order in q=s/8. Units are ℏ=c=1 and the measured constituent mass is one. The two charges are a Dirac particle and its antiparticle. The reduced Hamiltonian before elimination consists of the free Dirac field, mass counterterm and transverse photons, plus

    −√q ∫ j·A_T + (q/2) ∫ ρ(−∇²)⁻¹ρ,     j=ψ†αψ,   ρ=ψ†ψ.

Remove zero transfer. Subtract the filled free vacuum. Use the same on-shell one-line shift in the elementary sector, in the threshold and for both constituents of each intermediate pair. Momentum labels and the Hamiltonian clock are supplied. Apply the contact to the normalized low pair coordinates after first-order unitary photon decoupling. For a real pair oscillator X with free positive block H use the quadratic action

    ½ [ẊᵀẊ − XᵀH²X] + (fᵀ√(2H)X)²/(2c_m).

There is one rest cost c_m per test of binding strength. This prescription is a model choice. In original coordinates the inverse decoupling transformation generates the one-photon component −g_ai f_i/(R_a−D_i), summed over i, and the normalization −Y†Y f/2 at order s, Y_ai=−g_ai/(R_a−D_i) with √s stripped. The cancellation leaving the symmetrized exchange follows from (R−D)y+f=(R−z)y for y=f/(D−z) and the checked cloud contraction. Equivalently this defines a reduced nonlocal action on Coulomb-dressed fields. With ψ→exp(i√q χ)ψ, A→A+∇χ, the field exp(−i√q ∇⁻²∇·A)ψ is invariant for nonzero gauge modes. Opposite charges cancel the global phase. Undoing the dressing generates the longitudinal vertices. Transverse contact operators remain independent. No claim of a unique local microscopic completion follows.

**Proved selection rule under the projection.** Keep the pseudoscalar, charge-conjugation-even pair source with equal masses and a symmetric regulator. Charge conjugation is internal and commutes with momentum. A state consisting of this same neutral source and one spectator photon is odd. Its transition amplitude from the even sector under a charge-conjugation-invariant operator equals its negative, including at nonzero P. Equivalently the two charge-conjugate emission contributions cancel in projection onto that contact. The two components of an amplitude obey the same identity. [Lean](lean.log) checks the cleared integer cancellation, and [Z3](algebra.log) its real implication. This removes a diagonal one-spectator copy of **that same contact** from the even sector at this order. An odd pair plus a photon is even and contributes to ordinary exchange. An independently interacting odd annihilation channel, two spectator photons, extra pairs and other transverse operators are outside the exclusion. Negative-frequency pair propagation and Pauli blocking of the sea are distinct and both retained.

### The finite coefficients

For free energy e=√(1+p²), r=p−k, l=√(1+r²), w=|k| and S=1−[1+(p·k)(r·k)/w²]/(el), the reduced shift per s before rest subtraction is

    L(p)=(h/2π)³/16 Σ_k [−S/(w(l+w−e))+(2−S)/(w(l+w+e))+(1+p·r)/(w²el)].
    δ(p)=L(p)−L(0)/e.

The two transverse polarizations project onto the positive and complementary free bands with weights S and 2−S. Blocking a virtual vacuum transition removes its negative energy contribution. The difference of the two density projectors produces the third term. Virtual k range over 0<|k|≤2 in hℤ³. At h=1/4 the three contributions to the P=2 threshold slope are −.003132994,+.000262628,+.003360742 after rest matching. [All one-line sums](loops.log).

Take H=D+sV with D_i=e(p_i)+e(P−p_i). V is the Gauss exchange plus transverse exchange with the Hermitian average of the two energy denominators, plus diag[δ(p_i)+δ(P−p_i)]. In the exchange, changing the charged energies again would first enter at order s². [Model](model.py) and [root utility](scores.py) are unchanged copies of LAW-0203. The boost map of each quadrature shell, spin contractions and its Jacobian are external. The 10×26 quadrature of radius two omits the coincident photon cell. Loop sums and exchange use different projections of the same continuum vertices. No matching of all off-shell self-energy derivatives, full sea vertices at the contact, or local stress tensor is assumed. These are substantial limits on a microscopic interpretation.

The separated threshold is T=√(4+P²)+sW with W=2δ(P/2). Use independent copies on external momenta p in (1/4)ℤ³ with |p|≤4. For v=(P/2)/√(1+P²/4), the affine lower support through the symmetric charge energy with slope v holds at all 489 signed-permutation orbits by checking the largest axial projection. It suffices to check s=0 and 1 by linearity. The former is the free tangent inequality. [Support log](support.log) verifies the latter in the full and positive-only primary settings and full finer loop. Each positive photon costs at least |v k_z|, so radiation cannot lower the grid threshold. Equality is attained by a symmetric split without radiation. The tiny-P diagnostics use only a symmetric split outside the grid.

## Signed derivatives and stress

Write x=E² and B=Σ_{z=±E} fᵀ(H−z)⁻¹f. At x=m²+P² denote the free B,B_x,B_xx by b,d,j. Write l=B_s=−Σ yᵀV y and u=B_sx with y=(D−z)⁻¹f. The free b,d,j agree at rest and moving by the quadrature Jacobian. Solving B=c_m with c_m=B_rest(m²,s) gives

    X=∂s E²=(l_rest−l)/d,
    S′=(W−X/(2E))/(√(4+P²)−E),    R′=(u_rest−u−Xj)/d.

S is the binding deficit divided by the relativistic target and R is the pole residue divided by its rest value. Require both within 1% of unity and separately test their first variations. [Pair log](pair.log) encloses all values using Arb. The iteration solves the truncated matrix at s=1, after matching c_m at s=1. Endpoint signs and a positive-definite Schur test bracket the lowest pole. This sums only selected higher orders.

**Shared homogeneous stress test, conditional.** Couple the elementary and composite sectors to the same lapse N and longitudinal stretch a by N E(P/a) at fixed physical cutoffs. Their uniform energy and longitudinal stress read E and P∂_P E at unity. The integrated test of E∂_P E=P is E²(P)−E²(0)−P²=0. Normalize by P². Its first variation is X/P², or 2√(4+P²)W/P² at the threshold, equal to the elementary result at P/2. This tests a necessary integrated identity. It does not compute a conserved finite-wave gravitational vertex. At P=2 the elementary, deep and shallow variations are +.00069350, −.00096910 and +.00034728. They all pass 1% yet no common first-order rescaling of the longitudinal metric cancels all three.

| P | Deep S′ | Shallow S′ | Shallow R′ | Iterated deep S | Iterated shallow S | Iterated shallow R |
|---|---:|---:|---:|---:|---:|---:|
| 1 | .001253 | .011153 | .004924 | 1.001252 | 1.010608 | 1.005046 |
| 2 | .003854 | .034579 | .015449 | 1.003849 | 1.032988 | 1.015776 |
| 3 | .006509 | .058703 | .026385 | 1.006500 | 1.056228 | 1.026869 |

At P=2 the shallow derivative is .031117 on 6×14 and .032976 on 10×26 with h=1/8. On 6×14 the iterated P=1 shallow gap passes at 1.009636. The primary 1.010608 failure there is resolution-sensitive. No continuum extrapolation.

## Can a local correction hide the failure?

**Certified rival and exploratory witness.** A spatial Laplacian on the neutral vertex gives f→(1+sκP²)f, preserving charge, the entire rest response and the elementary sector. Then X gains −2κP²b/d, and R′ gains −2κP² in addition to the change via X. The twelve first-order gap and residue bands intersect inside [−.000110136,−.000088609], with [−.000110135,−.000088610] sufficient. Exact vanishing is impossible. [Exploratory after scoring](extension.md), κ=−.0001 also passes all twelve iterated tests with largest error .006960. This deliberately uses the scored cases. At P=.005 exact gap slope cancellation instead requires κ≈−.00014413 and −.00017961 at the two depths. [Rival log](rival.log). A preferred slicing can therefore hide behind the finite tolerance. No moving parameter entered the primary scores.

## A source-independent obstruction from the free shells

**Exploratory inverse construction, certified finite coefficients.** [Plan](shell.md) · [Partial fractions](shell.py) · [Intervals](shell.log). Use the invariant trial argument σ=E²−P². Each radial shell r has a common D_r and a_r=D_r²−P² independent of P. Put t_r=a_r−σ and F_ij=f_i V_ij f_j. Resolve the entire function of trial energy before imposing a contact cost,

    B₀=Σ_r b_r/t_r,                      b_r=2D_r Σ_{i∈r} f_i²,
    B₁=Σ_r [c_r/t_r+d_r/t_r²],
    c_r=2 Σ_{i,j∈r}F_ij + 4D_r Σ_{i∈r,j∉r} F_ij/(D_r−D_j),
    d_r=−4D_r² Σ_{i,j∈r}F_ij.

The signs follow from adding the two frequencies in −yᵀV y. Distinct shells give a divided difference of simple poles. Equal shells give the derivative. Direct response contractions independently agree with both the partial fractions and their energy derivatives.

Rescale each shell source by 1+s u_r. This adds 2u_r b_r to c_r and leaves d_r untouched. The **unique shell rescaling** that repairs all simple residues relative to an unchanged rest source is

    u_r(P)=[c_r(0)−c_r(P)]/(2b_r).

General within-shell changes perpendicular to f are invisible at this order. Even an energy-dependent order-s source regular at every free pole can only generate simple poles there. Equality on an open energy interval forces equal double residues by rational identity, or analytic continuation if an analytic source extends to each pole. An arbitrary energy-dependent source specified only below threshold need not satisfy this regularity. Singular sources, new coinciding states, a change to the propagation kernel or a lower-order amplitude in additional channels can evade this argument.

In lab exchange alone the same-radius states share a boost γ. For conserved on-shell currents the Coulomb and transverse terms combine to the invariant current contraction divided by the invariant transfer. Four external spinor normalizations then supply the inverse square root of the two products of boosted single-particle energies relative to rest. The two Jacobian square roots cancel that factor and leave 1/γ. Thus within a shell D scales as γ, f as 1/√γ and exchange as 1/γ, consistent with invariant d_r. This covariance argument assumes the projected singlet transforms with its pseudoscalar vertex. Independently the direct spin contractions give |d_r(P)−d_r(0)|<10⁻²³ in every tested shell. The reconstructed u_r cancels both lab gap and residue slopes to within 10⁻²² across both masses and all three P. This is an inverse consistency condition on a microscopic derivation, not a mechanism choosing that vertex.

With recoil, the normalized mismatch [d_r(P)−d_r(0)]/b_r is **below −.0001 on all 30 shells**. It is about −.00277395 on the innermost P=2 shell. Matching all simple residues leaves shallow S′=.002170,.008128,.017370. The last fails 1%. This excludes repair of the entire response by a regular source alone on this band. Two individual pole fits are weaker, as the derivative rival illustrates. A decisive next comparison is to derive a renormalized propagator and its contact vertex together, then check these two Laurent coefficients separately before any bound-state fit.

## Reproduction

Run `bash replay.sh` with the parent versions. SHA-256 freezes cover [primary inputs](freeze.sha256), [rival protocol](extension.sha256) and [inverse protocol](shell.sha256). Numerical proposals to the eigensolver are enclosed by Arb endpoints. The Lean lemmas check elementary cancellation and inconsistency implications only. Z3 tests real inequalities and exact SymPy reductions check identities. The action, charge-conjugation classification, current reduction and analytic continuation argument are analytical assumptions or derivations outside the proof kernel. A Lean simplification initially failed and was replaced by explicit negation. A diagnostic reader initially used an empty final slice and was fixed before interpreting the rival bands.

All logged paired integer endpoints use 10⁻⁹ ticks. The loop log gives edge terms (0 positive, 1 blocked, 2 constraint, 3 sum) and each two-line input on radial and angular orbits. The support log gives inverse spacing, included term count, number of strict tests and minimum nonsaturated margin. In the pair log the four initial numbers on score rows are radial size, inverse spacing, number of loop terms, P, followed by mass in hundredths. Paired endpoints then give S′, R′, X/P², elementary Ward derivative, iterated S−1, R−1, pole and elementary Ward errors, W, iterated E, coefficients of κ in S′ and R′, and the two κ values required for exact slope cancellation. Rest rows omit P and give b,d,j,l,u and the iterated cost and derivative. Band rows give lower and upper κ limits. The rival log gives κ required for the gap and for common elementary stress defect, then a flag for gap κ outside the primary intersection. Witness rows give iterated gap, residue and stress errors, then a pass flag. The shell log gives recoil flag, P, zero-based shell, u_r and normalized double mismatch. Corrected rows give mass tag and residual S′,R′. No apparatus was measured.
