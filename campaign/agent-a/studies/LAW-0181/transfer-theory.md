# From charged paths to a moving compact loop

## A new microscopic rule

Use the **same** unit oriented four-dimensional lattice, mass m=.1 and signed unit parallel transport for both populations. One is a four-component Wilson carrier on the lattice. The other is a complex charged scalar restricted to each square, with independent corner variables on different squares. There is no action on links alone. The scalar action is the graph Laplacian with mass,
$$
 S_f=\sum_p\left[m^2\sum_{j\in p}|z_{pj}|^2+
 \sum_{(j,k)\in\partial p}|z_{pk}-U_{kj}z_{pj}|^2\right].
$$
Choose the Wilson operator
$$
 D_W=(4+m)I-\tfrac12\sum_{\mu=1}^4
 [(1-\gamma_\mu)T_\mu+(1+\gamma_\mu)T_\mu^\dagger],
$$
where the Hermitian Euclidean matrices anticommute and square to I. The forward difference in the row at j uses the transporter from its positive neighbor back to j. Integrate compact links with normalized Haar measure, the corner variables with complex measure divided by π, and the Grassmann variables giving $\det D_W$. Use periodic links, antiperiodic fermion time for a thermal trace and the long-transfer limit for the vacuum. The Wilson term eliminates the fifteen extra light corners in the four-dimensional massless limit. The real part of the operator is ≥m, and γ₅ hermiticity pairs nonreal eigenvalues. The determinant is positive for positive m.

This design changes the microscopic degrees of freedom and the time prescription from [LAW-0180](../LAW-0180/flux/README.md). The noncommuting dynamics below follows from placing charged matter on **temporal** faces too. Equal axis weights, common m and the new face population are assumptions. The construction spends no extra continuous gauge coupling. An independent mass of the face field would be allowed by gauge symmetry. The old two-level interaction is tested [separately](charging/README.md).

## Elimination before taking a Hamiltonian

For a face with holonomy $e^{i\phi}$, diagonalize the twisted cycle with four momenta $(\phi+2\pi j)/4$. Write $a=8\,\operatorname{asinh}(m/2)$ and $r=e^{-a}$. Multiplying its four eigenvalues gives
$$
 w(\phi)=\det(m^2+L_\phi)^{-1}
 =\frac1{2(\cosh a-\cos\phi)}
 =\frac1{2\sinh a}\sum_{n\in\mathbb Z}r^{|n|}e^{in\phi}.
$$
It is the inverse determinant of a bosonic field. The sign matters. Time-like faces now convolve each spatial link with this weight. Integration over temporal gauge links projects onto the gauge constraint. In the electric Fourier basis the temporal factor, divided by its constant coefficient, is exactly
$$
 D=\exp[-a\sum_e|E_e|].
$$
At m=.1, $a=.39983352$, $r=.67043165$. A unit winding costs a finite amount. At m→∞, D suppresses all electric flux, and at m→0 its normalized eigenvalues approach one at each fixed integer. The two singular endpoints do not implement this finite transfer. In particular taking the temporal factor to identity at fixed spatial multiplication recreates the frozen-angle problem. A finite bare quadratic rotor kinetic energy would define a different model.

The spatial weight has curvature $\beta_f=1/(\cosh a-1)$ at zero. Exponentiating a quadratic Hamiltonian with coefficient $1/\beta_f$ would not give this exact integer spectrum. Nor is $-\log T$ a sum of logarithms of noncommuting factors. The analytic work bound in [source](source/README.md) does apply to the full Wilson transfer derived next, since the spatial factor commutes with any multiplication by a scalar Wilson string. Its numerical strip examples omit the mobile sea.

## Wilson matter in the positive transfer

Use a basis with temporal γ diagonal. The spatial part of the diagonal time block is
$$
 \begin{pmatrix}B&C\\-C^\dagger&B\end{pmatrix},
 \qquad B=1+m+\sum_{i=1}^3 (1-(T_i+T_i^\dagger)/2)>0.
$$
The upper time row subtracts the previous upper spinor, the lower row the next lower spinor. Solve the upper row and substitute into the lower. This advances the previous upper and present lower to the present upper and next lower with
$$
 Q=\begin{pmatrix} B^{-1}&-B^{-1}C\\-C^\dagger B^{-1}&B+C^\dagger B^{-1}C\end{pmatrix}.
$$
It is congruent to $\mathrm{diag}(B^{-1},B)$ by an invertible triangular matrix. Elimination supplies $\det B$ per time slice. Antiperiodic closing gives $\det(1+\prod Q)$ in time order, since the block recursion has final value minus the initial value. Equivalently this is the Fock trace of the ordered product of exterior powers $\Gamma(Q)$. The [square code](square.py) checks the determinant on two nonstationary backgrounds, with both choices of planar spin block. The lower spinor row is shifted by a time step in this representation. Gauge covariance under a change of frame gives the induced Fock gauge rotation on closing, divided by the determinant of the lower-spin frame from reordering the transported lower variables. Thus the empty reference subtracts two units per site. Equivalently transforming the two antiparticle slots back to holes adds the two filled slots to the occupation count. A uniform temporal twist gives $\det(1+z\prod Q)z^{-2V}$ with V spatial sites. A [follow-up comparison](twist.md) checks this multiplier at nonuniform temporal holonomy. For vertex transport $V_t$ replace each Q in the ordered product by $\mathrm{diag}(V_t,V_t)Q$ and include $\prod_t(\det V_t)^{-1}$ per lower plane component. [All 24 trials](twist.log) agree with the original spacetime determinant to relative tolerance 10⁻⁹. Omitting the factor passes trivial time links and fails every nontrivial trial. Projecting temporal links then imposes
$$
 G_x=n_x-2-b_x^{\rm ext}-\mathrm{div}\,E_x=0 .
$$
A positive-direction matter hop contains a lowering shift for the oriented electric register. At tail and head the occupation and divergence change together. Net additional charge on a periodic graph requires an opposite source. No gauge-invariant single free charged state on a closed neutral torus was assumed.

Let F be multiplication by the spatial face weights times $\det B\,\Gamma(Q)$ with the appropriate product over blocks. On a finite spatial graph this is bounded, positive and boundedly invertible for m>0. On the physical subspace the two transfer placements are
$$
 K=F^{1/2}D F^{1/2},\qquad T=D^{1/2}F D^{1/2}.
$$
They have the same positive spectrum. D is trace class and injective even before projecting. This proves compactness, positivity and absence of an exact null subspace after gauge reduction at finite volume. The real-time generator is $H=-\log(K/\lambda_0)$ with $\lambda_0$ the leading eigenvalue. The logarithm is generally unbounded. The familiar positive-transfer construction for lattice gauge systems is discussed by [Osterwalder and Seiler](https://doi.org/10.1016/0003-4916(78)90039-8). Here the positive Fourier weights and the Wilson factorization give the argument for this particular noncosine action.

## Why this is a genuine delayed response

Take $S=\sin\phi_p$ for a spatial plaquette with an independent cycle variable. S preserves Gauss. Its scalar level sets have Haar measure zero, hence S has no normalizable eigenvector even in the physical subspace. If every ground vector went to another ground vector under S, the restriction to the finite-dimensional top eigenspace of K would have an eigenvector. This is impossible. Consequently in the equal mixture on the ground space the positive-frequency spectral measure of S has **strictly positive mass**, including with the dynamical fermions. The zero-energy part drops from the commutator. With the sign $i\langle[S(t),S(0)]\rangle$ the causal response for t>0 is
$$
 R(t)=2\int_{0^+}^{\infty}\sin(\omega t)\,d\mu(\omega).
$$
The finite positive measure has a unique odd Fourier transform, so R cannot vanish identically. Its Laplace transform is analytic for positive real part and has no growing pole. This proves motion without any flux cutoff. It does not prove a bulk photon. The [square and connected strip](square.md) measure its size. The [phase audit](phase-test.md) tests whether extrapolating a massless pole is justified.

**A separate obstruction if only mobile matter is used.** As a control take a single ordinary complex scalar hopping everywhere with no face copies, no fermion and no pure link action. At fixed scalar field, rotate away its site phases. Each residual link angle then has an independent even density proportional to the exponential of a cosine with amplitude twice the product of endpoint magnitudes. The conditional mean of a sine loop vanishes. Two loops with disjoint edge sets therefore have zero sine correlation at every separated Euclidean time even after averaging scalar amplitudes. This control can move charge locally and still cannot reproduce the signal above. This argument does not apply to the Wilson determinant alone. The face population is a real change of hypothesis.
