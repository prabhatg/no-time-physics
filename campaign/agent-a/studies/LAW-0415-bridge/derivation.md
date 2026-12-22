# What a second path must buy

## 1. The symmetry question from [review 881](https://github.com/prabhatg/no-time-physics/pull/881)

On a local patch let a = (N₊−N₋)/(N₊+N₋) for counts exchanged by reversing a directed record. Leave empty patches unresolved. Charge conjugation and spatial reflection preserve these scalar counts. A CP-covariant, single-valued odd reading of the counts is identically zero. For a CP-invariant ensemble and selection the conditional distribution of J is symmetric. A hidden domain can still have J ≠ 0. Reversal of an ordering alone gives no transformation on color. Granting physical T and unit topological sectors makes exp(iθ) equal its conjugate at a symmetry fixed point, leaving both zero and π modulo 2π. This is a statement about an invariant action. It does not guarantee a T-invariant vacuum at π.

Consider a local order parameter z with values ±1/2. Give the same directed records (3,1) to the real control z=0 and either sign of the hidden field. For example choose neighboring Ising variables σ=2z with energy −J₀ σᵢσⱼ for J₀>0 and opposite boundary conditions. Let CP exchange signs, physical T exchange signs and conjugate amplitudes. Take U=diag(1,2,3), D with rows (1,1,iz), (0,2,1), (0,0,3). Then D(−z)=D(z)*, det(UD)=36, and the imaginary cycle of DD† is −18z. Multiplying D by (1+iz)/(1−iz) preserves both intensity matrices, all left mixing and reversal covariance. At z=1/2 the determinant gains a factor (−117+44i)/125. Bare angle fixed throughout. An anomalous change of variables would also shift that angle. These are different interactions. Setting z=a instead breaks CP explicitly in this assignment. A linear coupling of the odd field to a CP-odd color or gravitational density is also symmetry allowed unless extra charges forbid it. See [exact checks](exact.py).

## 2. The minimal communication test

Use canonical kinetic terms, ordinary left currents, nondegenerate positive diagonal up Yukawa and n down singlets. Divide the full mass matrix by the same electroweak scale v₀, approximately 174 GeV. At a fixed matching scale write

$$
F=\begin{pmatrix}Y&0\\ B&M_D\end{pmatrix},\quad b=M_D^{-1}B,\quad Q=I+b^\dagger b,\quad
H=YQ^{-1}Y^T,\quad K=H^{-1}.
$$

Y is real invertible, M_D is real invertible, and det Y det M_D > 0. Choose zero bare angle. With one singlet use M_D=M/v₀. In the two-contact version b comes from independent real and imaginary vectors with the odd part reversing sign. This is a supplied interaction. A common phase in b can be removed in the one-row mass problem. If YYᵀ is diagonal a right orthogonal rotation diagonalizes Y up to signs. Independent vector rephasings then make the three entries of b real, preserving weak currents. Allow a single real off-diagonal pair. [The finite witness](exact.log) has det F=6, a nonzero active–singlet phase and a nonzero light cycle. This does not guarantee radiative protection of the scalar couplings.

H is the zero-momentum Schur complement of FF†. K is **exactly** the active block of (FF†)⁻¹. Its physical spectral representation includes every eigenstate weighted by the inverse squared mass in the same units. Using the three light masses and a unitary V to set H is a leading decoupling calibration. No arbitrary nonunitary data set was replaced by a unitary identity in the finite theorem.

## 3. A lower bound with no choice of hidden phases

Assume row k of YYᵀ has no off-diagonal entry. Let v be the corresponding normalized row of Y transposed. Then
$$
H_{kk} K_{kk}=(v^T Q^{-1}v)(v^T Qv)=1+e_k.
$$
The eigenvalues of Q are in [1,L] with L=1+‖b‖₂² (spectral norm). Each eigenvalue u obeys u+L/u ≤ 1+L. Average with the squared components of v in the eigenbasis. Apply arithmetic–geometric mean to the two positive terms. This is the classical Kantorovich inequality. Thus
$$
4 L e_k \le (L-1)^2,\qquad
\|b\|_2 \ge \sqrt{2(e_k+\sqrt{e_k(1+e_k)})}.
$$
When H=V diag(y²)V† the key simplification is a sum of nonnegative terms
$$
e_k=\sum_{i<j}|V_{ki}|^2|V_{kj}|^2(y_j/y_i-y_i/y_j)^2 .
$$
No row-phase convention, determinant derivative or EDM conversion enters. [Arb](bounds.py) drops small positive pieces for two moduli and takes conservative endpoints in each nonnegative term. The inherited one-sigma inputs form a rectangle after widening each by five. This is a stress region, with no probability assigned to its corners.

|Only allowed pair|Isolated row|Central lower bound, rounded down|Lower bound over rectangle|
|---|---|---:|---:|
|12|3|18.648|14.36|
|23|1|11.580|9.77|
|31|2|22.165|18.87|

Specifically the LAW-0415 example b=(1,1,0)+iσ(0,1,1) has norm 2. Its maximum e is 0.8. The smallest certified e across choices exceeds 23. **The obstruction applies even to multiple singlets at fixed total spectral norm.** Parallel copies increase that norm. Arbitrary real Y with all rows connected, an up-sector contribution, corrections to the zero block, and running that fills a texture can evade the argument. The original example was an existence witness. Its algebra survives.

## 4. Is the cost attainable?

For one singlet write H=YYᵀ−xx† with x=Y b†/√(1+‖b‖²). Given a target H>0, put h=Hkk, k₀=Kkk, choose xk=r>0 and xi=−Hik/r elsewhere. Then A=H+xx† has exactly the required two zeros in row k. Rephase the remaining pair to make A real, transforming H and x together. A real Cholesky factor gives Y. With p=Y⁻¹x one has ‖p‖<1 by positivity of H, so b†=p/√(1−‖p‖²). This is a continuous family, with another common phase in the scalar completion. For s=h+r²,

$$
1+\|b\|^2=1+x^\dagger Kx=s(sk_0-1)/r^2.
$$

Minimizing gives r⁴=h(hk₀−1)/k₀ for nonzero e. This attains the spectral bound at the actual central e. A separate minimum of ‖x‖² is 2√(Σᵢ≠ₖ |Hik|²) by varying r. No simultaneous minimization is assumed. [scores.py](scores.py) uses the frozen r=y_b. All three reconstructed Grams agree within 10⁻¹⁰ relative error. Directly subtracting ‖p‖² from one lost precision in the inverse-cost diagnostic for the second reconstruction. The implementation now evaluates the positive identity above and checks the independent reconstruction.

The finite-mass consequence uses actual light couplings V and heavy couplings w, heavy squared mass λ and light moment Aₗ=Σlight Vα λα Vα†. With just one heavy state, YYᵀ=Aₗ+λww†. Row deficits Δi=|wi|² therefore obey

$$
\Delta_i |(A_l)_{jk}|^2=\Delta_j |(A_l)_{ik}|^2 .
$$

Use the cross product even when a denominator vanishes. [exact.py](exact.py) tests the relation outside the decoupling regime. The numerical ratio using H in place of Aₗ is conditional. The sharper five-error bound divides both off-diagonals by the common positive y_b² cos θ₂₃ cos θ₁₃, subtracts or adds the two lighter moduli and uses the exact dominant magnitudes. For pair 12 this gives **0.00557 < Δ₁/Δ₂ < 0.01073** at leading order. The exact finite relation need not yield those numbers for large deviations from unitarity. No such ratio is forced for several independent heavy columns.

## 5. A second bound without any texture assumption on real Y

Filling the upper right with C gives det F(C)/det F(0)=det(I−ZC), Z=bY⁻¹. Direct inversion gives K=Y⁻ᵀY⁻¹+Z†Z. The largest magnitude of the angle derivative per unit complex Frobenius norm of C is ‖Z‖F, attained along iZ†/‖Z‖F. The real direction Z† is silent near zero.

For any Hermitian T define I(T)=|Im(T₁₂T₂₃T₃₁)|, D(T)²=Σcyclic |T₁₂T₂₃|². The imaginary part of a product is bounded by the sum of each imaginary magnitude times the other two moduli. Cauchy gives I ≤ D times the norm of the three imaginary edges. For K those edges are the sum of cross products of real and imaginary parts of the rows of Z. Each cross product has norm at most half the squared row norm. Hence
$$
\|Z\|_F^2 \ge 2I(K)/D(K).
$$
Skip a zero denominator. The same proof for H=YYᵀ−xx† bounds ‖x‖² using H. For either matrix the numerator is |J| times the product of eigenvalue differences in magnitude. The result survives rephasing and arbitrary singlet count. For the full box ‖Z‖F>437. For a single row with only pair 12 allowed, put q=k₀−1/s and d=Σᵢ≠ₖ |Kik|². Since Z†=Kx/√(1+x†Kx),
$$
\|Z\|^2=q+d/q.
$$
Here d>k₀² throughout the box and 0<q<k₀. Evaluating at an upper bound on k₀ and a lower bound on d gives ‖Z‖>51,212. The exact derivative concerns a specified operator basis. It does not require a nonzero coefficient in nature.

**Identifiability challenge.** Even the exact K does not count heavy states. Write R=Re K, rotate R⁻¹ᐟ² Im K R⁻¹ᐟ² by O into a skew block with upper entry t≥0. Positivity implies t<1. Take Z=√t (1,i,0) OᵀR¹ᐟ². Then K−Z†Z is real positive with middle factor diag(1−t,1−t,1). Choose Y⁻¹ as its positive square root and b=ZY. This constructs a one-row realization when Y is unrestricted. Full finite spectra and heavy currents can carry more information.
