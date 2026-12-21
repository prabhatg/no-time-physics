# How much of the dimer family survives?

**On the periodic twelve-site ring the exact axes are −1/2 < γ < 3 at η=0 and η>−1 at γ=0.** Independently varying both parameters does not give a rectangular region. A second covering identifies none of the three Hamiltonian coefficients. The first excited triplet of the unperturbed parent eliminates both deformation directions. A calibrated spin-transfer measurement can then set the remaining scale.

## Frustration-free parents

Keep the [0397 conventions](../LAW-0397/rings.md). Write Pᵢ for the spin-3/2 projector on sites i,i+1,i+2, Qᵢ for spin two on i through i+3 and Fᵢ={Pᵢ,Pᵢ₊₁}. Bare letters denote sums. The Hamiltonian after removing a scalar is aP+bF+cQ. Use a=1, b=γ, c=η for the section tested here. In exchange units P=N/2+(4/3)(B₁+B₂/2). The two dimer coverings minimize each local projector separately. This is frustration-freeness. Any positive term annihilating this space can be added without changing the ground space. Both Fᵢ and Qᵢ kill the coverings. Fᵢ may have negative eigenvalues, hence the need for a boundary. Dimer parent families are established physics, see [Chertkov and Clark, sections on the Majumdar–Ghosh manifold and frustration-free systems](https://arxiv.org/abs/1802.01590) and [Kumar](https://arxiv.org/abs/cond-mat/0205072).

### Local bound and exact axes

On four consecutive spins set M=(Pᵢ+Pᵢ₊₁)/2. Then Fᵢ=4M²−2M. On spin two M=1, on spin zero M=0. In the spin-one multiplicity space the two triple projectors each have rank one and overlap of magnitude 1/3. For example their highest-weight vectors in the one-down-spin basis are proportional to (3,−1,−1,−1) and (−1,−1,−1,3). The remaining M eigenvalues are therefore 0, 1/3 and 2/3. Summing gives

    −(2/3)(P−Q) ≤ F−2Q ≤ (2/3)(P−Q).

For |γ|<3/2 one needs exactly 1+2γ+η>0. Sufficiency follows by lower bounding the Hamiltonian by (1−2|γ|/3)(P−Q)+(1+2γ+η)Q. Necessity follows from the fully polarized state. Equality means an extra zero eigenstate, so the original ground space is no longer exact.

The upper γ axis needs a larger block. [dimer.py](dimer.py) constructs integer matrices 3P,9F,12Q directly from symmetric spin projectors. All integer-spin multiplets have a representative in Sᶻ=0. In this 924-dimensional block on 12 sites, **3P has rank 922 and 3P+9F is positive semidefinite of rank 920**, by exact arithmetic. The latter has two extra nulls, both killed by Q. Thus 0≤γ<3 at η=0 follows by convexity. Beyond 3 an extra null at 3 has negative energy and cannot be lifted even by positive η.

Here is how to audit the integer certificate. Split cyclic translations by the order d of the character. On each orbit of length m divisible by d, take the first φ(d) translates of the coefficient vector of (xᵐ−1)/Φ_d(x). They span exactly that order by polynomial division, since their values vanish at all other roots of unity and the first φ(d) powers are independent modulo Φ_d. Distinct orders are orthogonal for translation-invariant operators. For each resulting integer basis U the code computes det(tI+UᵀAU) with FLINT. Nonnegative coefficients preclude positive roots, hence negative eigenvalues of the real symmetric block. The order of vanishing at t=0 gives its nullity. Only order four gains two nulls. Adding 12Q keeps both, proving their common annihilation. See [the exact block counts](dimer.log). This finite upper edge need not be universal. The numerical values at N=8 and 10 are 2.894389 and 3.049858.

### Complete joint section

The following matrix expression gives the boundary for every γ, without gridding η. Remove the two dimer directions. Take W with WᵀPW=I on this complement and set B=WᵀFW, C=WᵀQW. Write X for orthonormal columns spanning ker C and Y for orthonormal eigenvectors on its positive subspace divided by the square roots of their eigenvalues. Put T=I+γXᵀBX. The original ground space is retained **if and only if**

    T > 0   and   η > −λ_min[YᵀY + γYᵀBY − γ² YᵀBX T⁻¹ XᵀBY].

This follows from positive definiteness of the Schur complement in the [X,Y] basis. Equivalently I+γB+ηC must be strictly positive. This is an exact finite criterion. The following evaluations are numerical. At N=12, X has 66 columns, the first positive C eigenvalue is .05769013 and T>0 requires −2.65290713… < γ < 3. Both signs occur in XᵀBX, so a positive a is necessary within this family. Divide b and c by a to obtain the normalized section. The upper endpoint 3 is independently certified as above. No exact-arithmetic claim is made for the decimal lower endpoint.

|γ|η must exceed|
|---:|---:|
|−2.5|21.685392|
|−2|4.736947|
|−.5|0|
|0|−1|
|1|−3|
|2|−4.407518|
|2.5|−4.612346|
|2.85|−3.588399|

## Two states and one current

The primary numerical state test uses P, N=12 and singular-value cutoff 10⁻⁹. In Sᶻ=0 the first excitation has spin one, momentum π and energy .425511697 in P units. Center each of P,F,Q on this vector and stack the three action columns. Singular values are .22859986, .09100333 and zero within tolerance. Only P survives. This uses the state and its stationarity, without using its gap as a scale standard. It is a numerical result at this parent and size.

|Information supplied|Free directions in (a,b,c)|
|---|---|
|Either or both dimer states|3, subject to the cone|
|Dimer and first excited state of P|1, overall positive scale|
|Plus a calibrated nonzero spin flux response|0|
|Only stationary mean currents on the two real eigenstates|No additional constraint|
|Full complex action of the spin current on a dimer crossed by the cut|0 even without the triplet|
|Same action for a cut between singlets|All 3 remain|

The spin flux toward site 1 across 0|1 is i times the sum over terms crossing that cut of the commutator with the portion of Sᶻ on their right. The local divergence is i[H,Sᶻ₀] in ℏ=1 units. If D has a singlet on (0,1), the neighboring flux kills D, so the two actions differ just by sign. Indeed, each local term kills D and the right partial spin acting on D leaves only the split singlet, apart from contributions outside the support. The code verifies the equality directly. The three flux actions on normalized D have Gram matrix

$$
\begin{pmatrix}
  5/9 & 13/27 & 5/24 \\
  13/27 & 46/81 & 25/108 \\
  5/24 & 25/108 & 5/48
\end{pmatrix}.
$$

Its determinant is strictly positive by integer multiplication before rescaling. This rank statement charges the full action vector, which requires multiple matrix elements. On the excited triplet the three spin-divergence action columns also have full rank. With the energy density fixed to aPᵢ on the remaining ray, the oriented energy current i a² Σ_{i≤0<j}[Pᵢ,Pⱼ] uses only overlapping terms at this cut. Its action norm is zero on either dimer, .28311239 a² on the triplet. Its expectation vanishes on these real eigenstates. An action norm could be accessed through the mean square. The prescribed density convention is additional information.

### One scalar measurement after the triplet

Prepare exp(iπ Sᶻ₀/2)|D⟩=(|D⟩+i|v⟩)/√2 with |v⟩=2Sᶻ₀|D⟩. The initial derivative of ⟨Sᶻ₀⟩ is ⟨v|H|v⟩/2=2a/3+4b/9+5c/24. This is just one number. Once the excited state fixes b=c=0, it fixes a using an external time reference. A detector that is blind to this phase gives no such calibration.

For a finite-time test of a=1 versus 1.1, measure spin 0 in the Z basis after t=.08 in reference units. The up probability is 1/2+⟨v|sin(atP)|v⟩/2, since D is annihilated and the diagonal magnetizations of the two branches vanish by spin flip. It increases throughout this range because .08×1.1×12<π/2. The probabilities are .55314406 and .55841484. In **80,000** independent ideal preparations reject the unit scale at 44,484 or more up outcomes. The binomial upper tails give size .04948 and power .91156. This prospective design assumes exact timing, local phase control, specified direction of change and ideal readout. It involves no measured dimer data. A noisy scale fit must calibrate the time, state and detector jointly.

Run python dimer.py with the pinned dependencies and single-threaded BLAS. Exact certificates use integer matrices. The triplet, Schur boundary samples, current norms and probabilities use floating-point diagonalization.
