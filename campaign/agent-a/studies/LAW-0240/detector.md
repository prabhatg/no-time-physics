# When does a record require energy?

[Design](plan.md) · [Stronger test](sharpen.md) · [Lean](Record.lean) · [Z3 and adversarial instruments](sharp.py) · [Results](sharp.log) · [Finite counterexample](echo/README.md) · [Apparatus stress](apparatus.md)

For the specified interacting pair there is an exact minimum energy cost for information from any channel acting on A alone. That restriction is considerably stronger than allowing a detector to touch only A while A and B evolve. The latter admits an [exact counterexample](echo/README.md). All energy costs here are changes in the measured system at the unperturbed input. They exclude the work of constructing, maintaining, reading and resetting the apparatus unless explicitly added.

## A gap bound allowing feedback

Let H_AB have a unique normalized ground state Ω and gap Δ>0. The local state ρ on A is full rank. A smooth family through Ω has local tangent X=dρ/dθ at zero with Tr X=0. Fix an instrument independent of θ whose Kraus operators K_j act on A alone. Refine each outcome to one Kraus label. Define

    p_j = Tr ρ K_j†K_j,     c_j = Tr ρ K_j,
    v_j = p_j−|c_j|²,       D = ||ρ^(−1/2) X ρ^(−1/2)||op².

A zero-probability operator vanishes. The ground overlap after disregarding the result is Σ|c_j|². Consequently the measured energy increase E obeys E≥ΔΣε_j with ε_j=v_j. This is the spectral gap inequality and trace preservation. Set L=K−cI. In the derivative of p, write K†K=L†K+c*L+|c|²I. Cycling the trace and applying Hilbert–Schmidt Cauchy to A√ρ and B√ρ gives

    |Tr X A†B| ≤ √D ||A√ρ||₂ ||B√ρ||₂,
    |p′| ≤ √(Dv)(√p+|c|) ≤ 2√(Dvp).

The outcome Fisher information obeys **Δ I ≤ 4 D E**. Merging outcomes cannot increase I by weighted Cauchy. This permits dissipative operations and feedback local to A. Ancillas must initially be independent of AB. It is a one-shot bound. An observed long-time heating rate would require a model of repeated preparation and relaxation.

The coefficient 4 is sharp across systems. For a Bell ground state, H=Δ(I−|Ω⟩⟨Ω|), ρ=I/2, X=Z/2, take K±=(cos t I±sin t Z)/√2. Here D=1, E=Δ sin²t and I=sin²2t. The ratio approaches equality as t→0. The tangent can come from a slight change in Schmidt weights. Related work on [strong local passivity](https://arxiv.org/abs/1404.5081) concerns local energy extraction. Here the task fixes a record's parameter sensitivity.

If the local ground marginal is pure the conclusion can fail. A resonant excitation exchange maps |10⟩ to √(1−u²)|10⟩+u|01⟩ while fixing the vacuum. Reading the pointer in the X basis gives I=u² for a small input Y rotation and zero baseline field heating. An excitation-conserving unitary supplies the other columns. The final pointer measurement needs a phase reference. [Exact checks](probe.log) use u=.8.

## Sharp two-spin result

Choose Pauli operators and energy units with

    H = −J X₁X₂−h(Z₁+Z₂),   J=4, h=3/2,
    Ω=(2|00⟩+|11⟩)/√5,      spectrum (−5,−4,4,5).

Encode exp(−iθY₁/2). At θ=0 each reduced Bloch vector is (0,0,r) with r=3/5. Put s=4/5. The tangent on spin 1 is rX₁/2, so D=9/16. For an instrument on spin 1 alone, the exact minimum over all local instruments with Fisher information I is

    w²=I/r² ∈ [0,1],    l=√(1−w²),
    E_min(I)= 41/10 − √[73/4 − (12/5−6l/5)²].

**Derivation.** Refine to pure branches. Let a,b be their two Bloch vectors and T the 3 by 3 Pauli correlation matrix. Write b=(x,y,z), d²=y²+z², C²=1−|b|² with nonnegative d,C. The unconditioned second marginal stays fixed, so the average of z is r. In the Schmidt basis its unnormalized conditional state is √ρ (K†K)ᵀ √ρ. Thus p′/p=rx/s and I=(r/s)² average(x²). In Schmidt form T=diag(C,−C,1) before local rotations. Hence TᵀT=C²I₃+bbᵀ, Tᵀa=b, |a|²=|b|².

The branch score A=J⟨X₁X₂⟩+h⟨Z₁⟩ is bounded in magnitude by the sum of singular values of the matrix with two columns J T_x and h a. Indeed its pairing with two orthonormal directions is bounded by this sum in singular coordinates. The determinant of its Gram matrix is J²h²C²d². The squared sum is the trace plus twice the square root of that determinant. This gives

    A²+(Jd−hC)² ≤ J²+h² = 73/4.

Average inside this disk. Mean d≥r, and (mean C)²+(mean d)²≤1−(s/r)² I by mean-square inequalities. Thus mean C≤sl, and the second coordinate of the averaged disk point is at least Jr−hsl>0. The first coordinate can be at most the corresponding positive disk height. Since E=5−hr−mean A this proves the bound. Its monotonicity transfers it to unresolved sublabels.

**Attainment.** Use effects (I₂±wX)/2 and their positive square roots. On each branch rotate spin 1 around Y by ∓atan2(hw,Js+hrl). The optimized score is √[(Js+hrl)²+(hw)²]. Its square plus (Jr−hsl)² equals 73/4 exactly. Thus two outcomes suffice. At w=.8 the unfed instrument costs .36 for I=.2304. Optimal feedback costs .172201635. The simpler gap floor is .1024. At a unit measurement strength the sharp cost is .56588059.

![Information and minimum excess energy for one-spin operations](figure.svg)

The [Lean file](Record.lean) proves finite weighted mean-square and disk aggregation, the algebraic disk identity, endpoint inequality and saturation identity. The quantum reduction, SVD and analytic instrument construction are mathematical arguments above. [SymPy](probe.py) checks the ground state, a rational effect, feedback and feedback-free controls. [Z3](sharp.py) checks reduced inequalities. A numerical attack on 4,096 complex isometries with two through eight Kraus outcomes found no violation. The analytic saturating family was separately tested at 101 strengths. These are candidate results for independent scrutiny. No literature priority claim is made.

## Does a local conserved record exist?

For a jump on site 1 commuting with H, linear independence of I and X on site 2 forces it to commute with X₁ and Z₁. It must be scalar. [SymPy](probe.py) checks a one-dimensional local commutant and a four-dimensional joint one. On an open transverse Ising chain with nonzero fields and bonds the same argument strips any proper prefix. The outer bond first implies commutation with the edge X. Write the jump as A⊗I+B⊗X on that edge. Its Y term in the internal commutator can only come from the transverse field, so B vanishes. Continue inward. For an oscillator coupled through position, commutation with position and with kinetic energy likewise leaves only constants for smooth multiplication operators. A diagonal ZZ chain admits conserved local Z. Global energy measurement is another exception. No locality theorem for arbitrary field algebras follows.

## Why the contact counterexample matters

A time-independent detector coupled only at one site need not define Kraus operators of the form K_A⊗I_B. Under free AB propagation a signal can return through the adjacent site. The [exchange echo](echo/README.md) has I≈.09317 at T=2π, zero excess AB energy at the baseline and a finite prepared resource. Its pointer readout costs .25. Near this time an interval check still separates it from the strict single-site bound. It uses a different Hamiltonian, so the applicable comparison is the general gap bound under the counterfactual single-site premise. It does not violate the optimized curve. This is a direct obstruction to applying the curve indiscriminately to spacetime events.
