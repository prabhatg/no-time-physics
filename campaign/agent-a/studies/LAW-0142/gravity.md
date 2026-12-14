# B · Dynamical gravity and a test of a shared cone

[Post-review correction and finite-angle rival](errata.md)

## Action and prediction frozen before the component check

Test a **single characteristic shift for all physical polarizations**. In a common parallel frame, any two different shifts at a fixed nonzero calibration reject that hypothesis. Test separately the weaker claim that the full gravity multiplet has just two shifts with equal multiplicities. A third eigenvalue within this minimal sector rejects that claim. Neither test requires a choice of clock model.

Use the ungauged limit of the on-shell four-derivative action of [Liu and Saskowski, Eqs. 1.6–1.8 and 2.40](https://arxiv.org/pdf/2201.04690) and [the independent formulation, Eqs. 14–16](https://arxiv.org/pdf/2309.07637). In five dimensions, up to field redefinitions at this order, use

$$16\pi G_5\mathcal L/\sqrt{-g}= R-\tfrac14 F^2+\mathcal L_{AFF}+
\alpha\left[\mathrm{GB}-\tfrac12 C_{abcd}F^{ab}F^{cd}
+\tfrac18\mathrm{tr}(F^4)+\tfrac1{2\sqrt3}\epsilon^{abcde}A_e R_{abmn}R_{cd}{}^{mn}\right].$$

Here $\mathrm{GB}=R_{abcd}R^{abcd}-4R_{ab}R^{ab}+R^2$, C is Weyl, $\epsilon$ the oriented volume tensor, and $\alpha$ an unknown length squared. The two-derivative Abelian Chern–Simons term and the displayed quartic have no quadratic variation at zero background F. Take zero background fermions. The gauge field is the **graviphoton** of minimal supergravity. Equating it with electromagnetism in nature or the D3 probe photon would add a major unsupported premise.

In a parallel null frame use $ds^2=-2du\,dv+dx^i dx^i-T_{ij}(u)x^ix^jdu^2$, $i=1,2,3$, with real symmetric traceless T, $\epsilon^{uv123}=+1$ and $R_{uiuj}=T_{ij}$. Use a smooth finite sandwich, with flat in/out regions, and follow the central ray before a caustic. The metric is dynamical. Its curvature solves the vacuum field equations since $\mathrm{Ric}_{uu}=\mathrm{tr}T=0$, every quadratic curvature contraction in the metric equation vanishes, and the alternating product in the gauge source contains two u indices. The two-derivative family is discussed by [Gauntlett et al., §4.3](https://arxiv.org/pdf/hep-th/0209114). The tidal profile is freely prepared incoming gravitational radiation. This solves backreaction of the background through the stated order and includes the linearized coupled disturbances. The probe energy is infinitesimal. Its quadratic focusing and changes in the source have not been solved.

## Vary first, then diagonalize

Project on the leading null physical quotient. The three transverse vector polarizations a and five traceless symmetric metric perturbations h have squared norm $a^Ta+\mathrm{tr}(h^2)/2$ after removing a common normalization. The trace and longitudinal constraints are evaluated at zeroth order because corrections to a leading null eigenvector drop out of the degenerate first-order projection. Pure gauge variations have zero leading field strength or linearized curvature. Use a counterpropagating covector along dv. The fast fluctuation curvatures are $U_{ij}=\delta R_{vivj}=-\partial_v^2h_{ij}/2$. Use $[X]_0=X-I\,\mathrm{tr}(X)/3$.

* The purely gravitational Gauss–Bonnet equation gives $\delta H_{ij}=4[TU+UT]_0$ after projection. The Einstein variation is $-\Box h_{ij}/2$. This reproduces the type-N traceless operator of [Reall, Tanahashi and Way, Eq. 4.10](https://arxiv.org/pdf/1406.3379).
* The curvature–Maxwell term gives $-2\alpha T_{ij}\partial_v a_i\partial_v a_j$ in the quadratic density.
* The mixed term is $-4\alpha\epsilon^{ijk}a_k T_{ir}\partial_v^2 h_{jr}/\sqrt3$. Both curvature positions, the two antisymmetric pairs and the raised null index matter. Integration by parts gives reciprocal mixing. Changing orientation reverses its sign.

For $\Psi=(a,h)$ the leading propagation equation is

$$\Box\Psi+4\alpha M(T)\partial_v^2\Psi=0,\qquad
M=\begin{pmatrix}T&X\\ X^\dagger&L\end{pmatrix},$$

$$Lh=[Th+hT]_0,\qquad (Xh)_k=-\epsilon^{ijk} T_{ir}h_{jr}/\sqrt3.$$

Here the adjoint uses the physical norm. [gravity.py](gravity.py) constructs sparse five-dimensional Riemann tensors, raises null indices and contracts the three terms before comparing with these maps. It checks an arbitrary T with five symbolic entries. [Exact output](gravity.log)

Take T diagonal with eigenvalues $t_i$. Each cyclic pair $(a_k,h_{ij})$ sees

$$\begin{pmatrix} t_k & -(t_i-t_j)/\sqrt3\\-(t_i-t_j)/\sqrt3 & -t_k \end{pmatrix}.$$

Its square is $\tau^2 I$, $\tau^2=2\,\mathrm{tr}(T^2)/3$. In the diagonal basis $\mathrm{diag}(1,-1,0),\mathrm{diag}(1,1,-2)/\sqrt3$, L has diagonal $(-t_3,t_3)$ and off-diagonal $(t_1-t_2)/\sqrt3$. The same square follows. Rotation gives the identity for every T. Thus, writing $\ell=\partial_v$,

$$\det P_{\rm phys}(k)=
[k^2+4\alpha\tau(\ell\cdot k)^2]^4
[k^2-4\alpha\tau(\ell\cdot k)^2]^4$$

for the retained principal matrix, with eigenvalue shifts accurate to first order. For general null incidence away from co-propagation a null-frame rotation preserving $\ell$ aligns the leading probe with the opposite null leg and preserves the transverse type-N tensor up to rotation. Co-propagation gives zero correction. Both factors are Lorentzian null deformations in the perturbative regime.

**A single cone fails.** For a generic tide each vector polarization overlaps both branches, and a prepared graviton need not stay a graviton. For a repeated tidal eigenvalue one block decouples. A claim that each individual photon always samples both branches would be false. At $T=\mathrm{diag}(1,2,-3)$ the eight values without mixing are $\pm1,\pm2,\pm3,\pm2\sqrt{21}/3$. With mixing only the last pair remains, each fourfold. One must diagonalize the joint system.

## Inverse and independent symmetry checks

Allow coefficients $(c_1,c_2,c_5)$ of GB, CFF and the mixed term in place of $(1,-1/2,1/(2\sqrt3))$. With the common 4 removed the cyclic block has diagonals $-2c_2t_k,-c_1t_k$ and off-diagonal $-2c_5(t_i-t_j)$. The pure diagonal tensors already set the two shifts. Matching both in every block at generic T requires a traceless block and its square fixed. Equivalently

$$2c_2=-c_1,\qquad 12c_5^2=c_1^2.$$

For nonzero $c_1$, even if only the *set* of two shifts is required, a block with both eigenvalues equal would have to be scalar and proportional to $\tau$ for all generic tides, impossible for a fixed multiple of $t_k$. The conditions suffice. No spectral test here determines orientation, the absolute coefficient, quartic gauge terms or supersymmetry itself.

[The multiplet calculation](multiplet.py) approaches the same ratios through representation theory. For the massless five-dimensional gravity multiplet see [Dedushenko and Witten, Eq. 4.1](https://arxiv.org/pdf/1411.7108). The four preserved supercharges of the vacuum plane wave act as two oscillators on the counterwave. Assuming elastic intertwining with these charges, the bosons form the spin doublet times spin 3/2, decomposing into spin one and two. The linear traceless rank-two operator in the spin-3/2 endomorphisms occurs once. Fix its scale by the pure spin-two diagonal. Then it is $-2T_{ij}J_iJ_j/3$ acting on the spin-3/2 factor. Using Pauli matrices, embed h by $h_{ij}\sigma_j/2$ and vector k by $i\sqrt3(\delta_{ik}I-\sigma_i\sigma_k/3)/2$. These vector-spinors are sigma-traceless. The code verifies the Casimir, orthonormality and all five projected matrices. [Output](multiplet.log)

This algebra has precedents. Spin-3/2 quadrupoles realize five Clifford matrices in [Murakami, Nagaosa and Zhang, Appendix A](https://arxiv.org/pdf/cond-mat/0310005). A related axial stress–current block occurs in the conformal collider of [Córdova, Maldacena and Turiaci, Eq. 5.14](https://arxiv.org/pdf/1710.03199). Neither reference is a measurement of the propagation studied here. No priority claim is made.

## A normalized transfer and an order test

For fixed axes $T(u)=f(u)T_0$, use carrier $e^{-i\omega v}$ and remove the universal geometric-optics transport. Put $Z=M(T_0)/\tau_0$, $\theta=2\alpha\omega\tau_0\int f\,du$. The retained transfer is $\exp(-i\theta Z)$. For photon k the conversion to $h_{ij}$ is $(t_i-t_j)^2\sin^2\theta/(3\tau_0^2)$. The sum of the three squared differences is $3\,\mathrm{tr}(T_0^2)$. Consequently the unpolarized photon-to-graviton fraction is $\sin^2\theta/2$, while the reverse fraction is $3\sin^2\theta/10$. Their multiplicity-weighted fluxes agree. At $(1,-1,0)$ the three weights are $(1/4,1/4,1)$. A calibration of one eigenphase splitting predicts polarized conversion. Power lost from the photon sector is accounted for by the graviton sector in this lossless model.

**Exploratory test with two pulses.** Polarization of the square identity gives $\{M(T),M(S)\}=(4/3)\mathrm{tr}(TS)I$. Use the normalized Z above at $(1,-1,0)$, and X here for the full normalized matrix of a second tide with $S_{12}=S_{21}=1$ only. Then $XZ=-ZX$ and $XZ a_1=a_2$. For incident $a_1$ and a photon analyzer $(a_1+a_2)/\sqrt2$, the absolute probability difference for Z then X versus X then Z is

$$P_{ZX}-P_{XZ}=-\tfrac12\sin(2\theta_Z)\sin(2\theta_X).$$

The minus sign comes from the two factors of $-i$. The symbolic check rejected the opposite sign. Local two-branch degeneracy does not imply a single integrated phase under changing axes. The test assumes the same parallel frame, weak separated sandwiches, matching geometric transport, no hidden lens or absorption and no postselection on surviving photons. Local single-pulse corrections cancel at the leading order in the *difference* only if those controls hold.

Require $|\alpha T|\ll1$, wavelengths small compared with background variation and focusing lengths but large compared with the EFT cutoff length. The full trigonometric expressions describe exponentiation of the leading matrix. The controlled weak-angle conversion begins at order $\theta^2$ since there is no Einstein–Maxwell mixing at zero background gauge field. Accumulation to large angles or interpreting either shift as a UV signal speed would require a separate analysis. This ordered-wave comparison assumes prepared pulses and the Lorentzian equations. It supplies no autonomous clock.
