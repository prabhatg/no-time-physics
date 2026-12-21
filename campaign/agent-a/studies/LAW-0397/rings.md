# Recovering six local couplings from a spin-ring vacuum

**The vacuum can pick a direction in coupling space.** On all four tested rings it picks just one for each of the three small positive frustrations. It picks two at the Heisenberg point, and **three** for a dimer vacuum. At the latter point, there are even noncommuting Hamiltonians sharing the entire ground space. Integrability is a sufficient explanation for some failures of inference. The exact finite criterion is the rank of the map below.

## Finite criterion and independent check

Write D_ab = S_a·S_b with S = σ/2 and indices relative to each translated origin. Fix the basis O = (B₁, B₂, B₃, F₁, F₂, F₃) where B_r sums D_0r, and the F terms sum D₀₁D₂₃, D₀₂D₁₃, D₀₃D₁₂ respectively. The preparation Hamiltonian is B₁+jB₂. Identity terms are removed. The metric on the six coefficients is Euclidean in these stated units.

For a pure state ψ, place (O_a−⟨O_a⟩)ψ/√N in column a of V. The real symmetrized per-site covariance is C = Re(V†V). For every real h, hᵀCh = ‖Vh‖². Its kernel is exactly the space of operators in this basis having ψ as an eigenvector. This is the [Qi–Ranard](https://arxiv.org/abs/1712.01850) and [Chertkov–Clark](https://arxiv.org/abs/1802.01590) construction. Ground-state status needs a lower-spectrum check. A one-dimensional kernel identifies a Hamiltonian up to scale in this basis if it contains one, and ground ordering fixes the sign for a nonconstant operator. Identity shifts and overall positive rescaling remain invisible. In higher nullity a nondegenerate, gapped, finite-volume ground state stays a ground state for sufficiently small perturbations in any other null direction by the operator-norm eigenvalue bound. A degeneracy requires more care.

[rings.py](rings.py) uses the whole zero-magnetization sector, including all momenta and parities. Each integer-spin multiplet contains an Sᶻ=0 vector. We use a reproducible Lanczos start, solve the two lowest energies, require their difference above 10⁻⁶ for j≤.2 and a ground residual below 10⁻¹⁰. S_i·S_j is implemented by swap/2−I/4. Squaring singular values of V avoids subtracting nearly equal second moments. The test labels per-site eigenvalues below 10⁻¹⁰ null. The diagonalization uses floating-point arithmetic without interval certification.

|N|g at j=0, two nulls|g at .05, one|g at .10, one|g at .20, one|
|---:|---:|---:|---:|---:|
|14|0.8863|1.3547|2.0810|3.7359|
|16|2.2306|3.0724|4.3113|7.1321|
|18|3.6967|4.8489|6.5183|10.3066|
|20|5.0628|6.4599|8.4773|13.0390|

Entries are **10⁶ times the first positive covariance eigenvalue g**. Log-log slopes against N are +4.874, +4.370, +3.931 and +3.498. At j=0 the positive level is the third sorted eigenvalue, with the first two zero. No faster-than-1/N collapse occurred on this grid. Four small rings do not identify the thermodynamic limit. All unique directions normalized to h₁=1 recover j to eight decimals and other components below 10⁻⁸. These are synthetic recoveries of supplied inputs. See [complete spectra, residuals and scaling](rings.log).

The second null at j=0 is Q₄=B₂+4(F₂−F₃), equivalent up to B₁ and scale to the even [Grabowski–Mathieu charge](https://arxiv.org/abs/hep-th/9411045). Independent full-Hilbert-space integer Pauli multiplication gives [B₁,Q₄]=0 but [B₂,Q₄]≠0 at every tested size. The normalized state residual ‖Vq‖/‖q‖ rises from below 10⁻¹⁰ to .03536 at N=20, j=.20. Noncommutation alone would not establish that the state changed.

## Exact adversary at j=1/2

Let P_i be the projector on spin 3/2 on a consecutive triple. Then P_i=1/2+(2/3)(D₀₁+D₀₂+D₁₂) and ΣP_i=N/2+(4/3)H_MG, where H_MG=B₁+B₂/2. Each alternating product of nearest-neighbor singlets has a full singlet inside every triple. All P_i annihilate it. Define F=Σ{P_i,P_{i+1}} and Q the sum of projectors on spin two over consecutive four-site windows. Pauli multiplication or total-spin decomposition gives

    (9/4)F = 3N/2 + 6B₁+4B₂+B₃ + 2(F₁+F₂)
    Q = 5N/16 + (5/12)(3B₁+2B₂+B₃) + (F₁+F₂+F₃)/3.

For the first identity use {D_ab,D_bc}=D_ac/2. For the second use S_total²(S_total²−2)/24 on each quadruple. Squaring P_i±P_{i+1} gives ±F≤2ΣP_i. A spin-two quadruple has spin 3/2 on its first triple, so 0≤Q≤ΣP_i. Consequently

    ΣP_i + γF + ηQ ≥ [1−2|γ|−max(0,−η)] ΣP_i.

Whenever the bracket is positive, the deformed parent has **exactly** the original ground space, since F and Q kill that space. These three directions are independent even after removing identity. The tested dimer products have no fourth null. Any superposition of the two coverings, including a translation eigenstate, retains at least the three nulls. For every tested ring the coefficient of X₀ Z₂ Y₃ Z₄ Z₅ in [H_MG,Q] is +i/192, verified by integer multiplication of 8H_MG and 48Q up to scalars. Thus a conserved charge of H_MG cannot explain all these extra directions. This does not classify the model's integrability. A singlet-only probe is especially vulnerable to unobserved higher-spin penalties.

## Two exploratory cross-checks of prior methods

1. **Stationary commutators.** Following [Bairey, Arad and Lindner](https://arxiv.org/abs/1807.04564), use a fixed probe R=B₁+B₂/8. Form K_ab=−⟨[[R,O_a],O_b]⟩/N. A stationary Hamiltonian lies in its right kernel. Only overlapping local terms contribute. With real wave functions it evaluates to 2⟨[R,O_a]ψ,(O_b−⟨O_b⟩)ψ⟩/N. The right nullities from singular values below 10⁻¹⁰ agree with covariance at every j≤.2 and size. This is a separate diagnostic on the same states. A probe equal to B₁ alone would automatically lose a row direction from Q₄ and another from B₁.
2. **Geometric parent search.** Following [Turkeshi et al.](https://arxiv.org/abs/1807.06113), [bwparent.py](bwparent.py) traces the exact wave function down to a contiguous interval. It fits a Gibbs generator summing internal r=1,2 bonds, weighted at their midpoints x by sin(πx/N)sin(π(L−x)/N)/[(π/N)sin(πL/N)]. Site centers are half-integers. Minimizing D(ρ_exact‖ρ_model) equates weighted moments. The code checks gradient below 10⁻⁸ and compares the physical ratio with one adjustable scale against two adjustable coefficients. This is a misspecification diagnostic on known wave functions. An extra fit parameter can only lower training loss. At N=20, j=.20, independent L=6 and L=8 fits return .182015 and .190702 despite L=8 residual only .005462 nats. Holding the true ratio gives .005777. At j=0, L=8 the best scale on the true ray is 3.983470, near 4, yet the two-parameter inversion reports a spurious .007652. The additional parameter improves loss by only .000102 nats. By contrast, one coefficient ratio recovered by covariance at j=.20 predicts the exact same ratio at either cut. [All 28 geometry fits](bwparent.log) give population risks for the exact states. No extra empirical model credit is assigned.

## Lab cost at 5% size and at least 95% power

Assume independently prepared identical states and ideal local Pauli readout. Preparation bias or correlated drift cannot be reduced with this guarantee.

* **Six-term covariance.** Measure connected products of two- and four-spin operators on arbitrary translates, expanding into Pauli strings of up to eight sites. More precisely, for each of 21 symmetric entries draw one Pauli term from each extensive operator with probability proportional to absolute coefficient. Their coefficient sums are Nw_a with w=(3/4,3/4,3/4,9/16,9/16,9/16). Use one copy for their signed symmetrized product (zero if anticommuting) and two other copies for the separate measurements whose outcomes are multiplied. Subtract and rescale by Nw_aw_b to get an unbiased per-site entry sample. The normalized difference lies in [−2,2]. Hoeffding and a union bound ensure operator error below g/2 with probability at least .95 using more than 32N²‖w‖₂⁴ ln(42/.05)/g² triples per entry. Indeed a normalized entry error u implies norm error ≤Nu‖w‖₂². Thresholding the relevant eigenvalue at g/2 distinguishes zero from ≥g by Weyl's bound. The total cost is 63 times that triple count, a conservative sufficient budget. At N=20 the .05, .10, .20 costs are 9.05×10¹⁷, 5.25×10¹⁷, 2.22×10¹⁷ copies. Full tomography by this protocol is impractical. For K above, one Pauli draw per entry has absolute bound W=4(3/4+3/32)(3/4)²·6·9=102.515625 from the two overlap counts. For smallest positive singular value s, 36×ceil[288W² ln(72/.05)/s²] shots suffice, still about 8.88×10¹⁶ at N=20, j=.20.
* **Restricted binary intervention.** If the only choices are B₁ or B₁+jB₂ at specified j, take A=X₀Y₁Z₃. Then a=⟨i[A,B₁]⟩ and b=⟨i[A,B₂]⟩ satisfy a+jb=0. The code verifies b>0, checks this identity to 10⁻¹⁰, and obtains a=−.0810679 and b=.4053397 for N=20, j=.20. The absolute Pauli coefficient sum is five for each commutator. Pick a term with probability proportional to absolute coefficient, and multiply its measured sign by five, including the coefficient sign. The result estimates a with at most four-site strings. Reject B₁ below a_alt/2. Each one-sided error is ≤.05 with ceil[8·5² ln(20)/a_alt²] copies. At N=20 for j=.05, .10, .20 budget **1,832,342, 426,082, 91,167** independent preparations respectively. As j→0 with b finite and nonzero the cost scales as j⁻². This cheaper test cannot certify uniqueness over six terms. An unmodeled offset ≥|a_alt|/2 defeats the midpoint guarantee.

These checks use NumPy 2.x, SciPy and single-threaded linear algebra. Per size the Lanczos start is a Gaussian vector from seed 1000+N. Numeric logs retain rounded values for cross-machine checks. The Pauli identities are finite integer calculations. No Lean claim is made for the eigensolver, measurement error model or extrapolation.

## Exact rank at the dimer product

Here is an analytic check on all six columns, developed in adversarial review. On each oriented singlet write |tᵃ⟩=S_Lᵃ|s⟩, so S_Rᵃ|s⟩=−|tᵃ⟩ and ⟨tᵃ|tᵇ⟩=δ_ab/4. Also S_Lᵃ S_Rᵇ|s⟩=−δ_ab|s⟩/4−i ε_abc|tᶜ⟩/2. Expanding the two inequivalent translates of each operator and dropping the vacuum component leaves only three excitation sums. They are Σ_a |tᵃ tᵃ⟩ on adjacent dimers, the same on dimers separated by one singlet, and i Σ_abc ε_abc |tᵃ tᶜ tᵇ⟩ on consecutive triples, each summed over the leftmost dimer. For example B₁ has only the crossing translate, with a minus sign, and B₂ has two like-endpoint translates with plus signs. The triple sign convention does not affect the Gram matrix. In that basis the respective amplitudes as rows are

    −1   2  −1     0    −1/2    1/2
     0   0  −1    1/4    1/4    3/4
     0   0   0    1/2   −1/2    0.

Distinct sets of excited dimers are orthogonal on the rings considered. The squared norms per site are 3/32, 3/32, 3/64 respectively, by counting spin components and N/2 starting positions. Thus the covariance is the Gram matrix of these three independent rows with those weights. Its nullity is exactly three for one dimer product. The code checks the entire matrix to 10⁻¹². This avoids inferring exact rank from the numerical threshold. The parent-family phenomenon is prior work, including [Chertkov and Clark](https://arxiv.org/abs/1802.01590) and earlier [dimer constructions](https://arxiv.org/abs/cond-mat/0205072). The explicit cone, commutator word and rank are scoped checks in the frozen basis.
