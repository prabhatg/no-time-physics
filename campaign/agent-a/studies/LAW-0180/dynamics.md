# What survives when the particle carries its field?

## The postulate

Use the [LAW-0179 polarization medium](../LAW-0179/dynamics.md), one charged ring per square of an oriented cubic torus of side L. Lengths below count links. Energies count J and durations count ℏ/J. Set all three units to one. The face orbital has canonical, mean-free phase and number variables θ,n. B takes cyclic differences, $L_f=B^\dagger B$, R copies signed edges to face sides and C copies vertices to face corners with face means removed. Thus $BC=Rd$ for the vertex gradient d and $R^\dagger R=4I$. After eliminating the auxiliary connection the medium has
$$
 H_f=n^\dagger L_f n+\|B\theta-RA_*\|^2/4,\qquad A_*=R^\dagger B\theta/4 .
$$
We couple a **new** mobile defect to this composite connection. Minimizing again with a hopping-dependent auxiliary potential would define another theory. A bounded microscopic face occupation cannot support the translations below. We retain the unbounded Gaussian postulate. Its neutral vacuum has inertia 1/2 and magnetic stiffness 1/8, hence wave slope 1/2. There is no filled sea. Number conservation leaves this zero-defect result unchanged exactly.

At each vertex put another four-site orbital with $H_0=2I-T-T^\dagger$ for the cyclic permutation T, contact $P_0=|0\rangle\langle0|$, and a two-component spin. Denote the site by x, the positive unit step by i and its edge current by j. Suppress the uniform harmonic of each component in $j_0$. The full extra term is
$$
 H_d=H_0+\sum_{x,i}\left(i_{\rm imag}|x+i\rangle\langle x|\otimes P_0\otimes\sigma_i
 \otimes W_{x,i}+\mathrm{h.c.}\right),\qquad
 W_{x,i}=\exp(i_{\rm imag}e\,j_0^\dagger A_*).
$$
Here $i_{\rm imag}=\sqrt{-1}$, e=1 unless stated. A fixed-number offset of 6 bounds the shifted one-defect Hamiltonian below by zero since hopping has norm ≤6. Subtract this optional offset and the common static minimum when comparing dispersions. Bounded hopping preserves self-adjointness on the oscillator domain. This ensures unitary stability, without identifying the prepared state as the interacting ground or its response as passive.

In the sector with defect at x impose $C^\dagger n=e(\delta_x-1/L^3)$. A forward W adds $eB^\dagger Rj_0/4$ to n. Its divergence is exactly the change in the right side. The adjoint undoes it. The harmonic subtraction reaches every parallel edge and the neutralizer is imposed. Strict finite-volume locality has a cost here. The lowest static cloud for density ρ has
$$
 n_\rho=L_f^+ C (C^\dagger L_f^+ C)^+\rho.
$$
In mass coordinates $X_f=(2L_f)^{-1/2}\theta$, $p=(2L_f)^{1/2}n$ the static shift fixes just the zero-mode momentum. Quotient its phase, fix harmonic modes and quantize all positive oscillators. Use their vacuum in each static preparation. Every translation of charge also displaces these oscillators. [Independent constrained calculation](transport/README.md).

## Three distinct meanings of speed

**Bare slope.** With e=0 write $s=\|\sin k\|$. The contact shifts the ring by $uP_0$, $u=\pm2s$. First projecting onto $g=(1,1,1,1)/2$ gives hopping 1/4 and energies ±s/2. Keeping the full orbital gives $E_\pm=\pm s/2-5s^2/16+O(s^3)$. Both slopes agree with light at the origin, but the lower branch immediately exceeds speed 1/2 in magnitude. [The full maximum](band/README.md) is 1.08623035214, with eight low crossings and other branches. A common J, the choice of one corner and pairwise anticommuting spin links supply the match. Neither the Ward identity nor the lattice mandates these choices. A change of spin frame alone preserves the result, while equal-norm commuting links fail isotropy.

**Current at unit charge.** Let $D_x$ sum the orbital-projected, Wilson-shifted forward translations along the first axis with spin factor $\sigma_x$ and without the imaginary prefactor. The signed particle current summed over that axis is $V_x=D_x+D_x^\dagger$, by the number continuity equation. It is also the derivative with respect to an imposed uniform hopping twist in the chosen sign. It has norm ≤2. It counts directed defect steps, including boundary crossings. The compensating harmonic current of the medium is excluded.

Start at the contact corner, spin +x, at site 0 with its ground cloud, state l. Then $r=D_x l$ is normalized and orthogonal to l. For L≥8, $(l\pm r)/\sqrt2$ have currents ±1 and their incoherent mixture has zero. Preparing this superposition requires the field correlation. Simply putting the right cloud at its static minimum gives .753418 on 64³ for the positive phase. [Cloud Gram check](current.log). The two-dimensional rotation in the code represents only the action on the left vacuum, with a freely completed orthogonal column.

For either correlated preparation ψ, after common offsets,
$$
 \|H\psi\|\le 6+\sqrt6+\sqrt{(3/2)^2+4(3/2)}<11.5 .
$$
The middle term comes from the ring acting on a corner. The last is a conservative second-moment bound for the kicked vacuum with work ≤3/2 and frequency ≤4. The left and right positions are orthogonal. Thus $|\Delta\langle V_x\rangle|\le 2\|V_x\|t\|H\psi\|<46t$ for positive t. Through .01 the positive preparation stays above .54 and the mixture below .46. The same inequality applies componentwise to the mixture. In the uniform projection $\|V_x\|\le1/2$ and these initial currents are divided by four. This refutes a proposed bound on every full current. The state has interband coherence and already spans two sites. It says nothing by itself about a signal front or an asymptotic mobile pole.

**Dispersion with all oscillators active.** The next theorem controls the model projected onto g before coupling. The Hilbert space still contains all vibrations. It is stronger than the approximation that keeps only ground clouds, whose slope .376709 at side 64 need not be the dressed speed.

## Strict axial bound in the projected theory

Use a frame centered on the particle. Identify the cloud spaces by lattice translation and subtraction of the static minimum. A step acts by an orthogonal translation of the positive modes and a momentum displacement, up to a scalar phase. In a momentum fibre with continuous boundary twist k the Hamiltonian becomes
$$
 H(k)=H_{\rm osc}+\frac14\sum_i(i_{\rm imag} e^{-i_{\rm imag} k_i}\sigma_i S_i+\mathrm{h.c.}) .
$$
$H_{\rm osc}$ is vacuum-subtracted. $S_i$ is unitary on the full physical oscillator space. This form follows by translating the new site back to the origin after each forward hop. Physical untwisted momenta form a discrete subset. The continuous family defines slopes without treating those discrete points as a continuum. The hopping norm is ≤3/2.

**Displacement cannot stay bounded.** For a straight path j of m successive steps, $S_x^m$ shifts mass momenta by c, the projection of $\sqrt{2L_f}B^\dagger Rj/4$ onto positive modes up to overall spatial translation. Its squared norm is twice the transverse work $W_T$. The static pieces telescope. Define the raw bilinear form
$$
 W(a,b)=a^\dagger R^\dagger B L_f B^\dagger R b/16.
$$
Take a width-one rectangular loop z with j as one side, $m\ge2,\ L\ge m+2$. It has no harmonic or endpoint charge, so its kick is already physical. In sixteenths, each link costs 24, each oriented right turn contributes −4 to a cross term, and opposite sides on one square contribute +2. For z there are four turns and m opposite pairs. Hence
$$
 W(z,z)=(13m+4)/4,\quad W(z,j)=(13m-4)/8,\quad
 W_T\ge\frac{(13m-4)^2}{16(13m+4)} .
$$
This uses Cauchy on the physical projection. [Integer incidence](bound.py) checks 127 lengths. [Independent Fourier subtraction](path.log) on 128³ gives 95.338619 against the bound 51.254785 at m=64. For charge e multiply work by $e^2$. A change in each displacement by a translated fixed cloud minus itself alters the long vector by at most twice that cloud norm. A uniformly bounded such correction cannot eliminate growth. A nonlocal rule assigning just the static final cloud to every move erases closed Wilson signals and evades the premise.

**From recoil to velocity.** For unit ψ with $\langle H_{\rm osc}\rangle\le E$ and any real unit direction v,
$$
 \|p_v\psi\|\le(\sqrt E+\sqrt{E+4})/\sqrt2\le\sqrt{2E+4}.
$$
Indeed the annihilation part smeared by $\sqrt{\omega}v$ has squared norm at most E by Cauchy, and the creation part adds at most $\omega_{\max}=4$ by the commutator. Take $U=\sigma_x S_x$, v aligned with c and v′ the translated direction. The identity $p_v U^m-U^m p_{v'}=\|c\|U^m$ and a matrix element in ψ imply
$$
 |\langle U^m\rangle|^2\le(4E+8)/W_T .
$$
Phase U to maximize its real mean. The norm distance between ψ and the mth phased iterate is at most m times the one-step distance by unitarity. Squaring gives $1-|\langle U^m\rangle|\le m^2(1-|\langle U\rangle|)$.

On any spectral subspace through energy 2, E≤7/2. At m=64, L≥66, $22/(42849/836)<4/9$. Thus for any such ψ
$$
 |\langle U\rangle|<1-1/12288,\qquad
 |\langle H(k+\delta\hat x)-H(k)\rangle|\le|\sin(\delta/2)|\,|\langle U\rangle|.
$$
At finite L positive oscillators have compact resolvent and bounded hopping preserves it. For ordered eigenvalue n below the cutoff at both endpoints, apply min-max using the first n eigenstates at each endpoint in turn. Their **entire spans** obey the energy bound. Every such branch has axial Lipschitz constant at most **12287/24576 ≈ .49995931**. This covers degeneracies and the ground branch, which is ≤0 by averaging vacuum trials over spin. The bound carries to pointwise limits of these branches where the cutoff holds. For any fixed finite energy cap and fixed nonzero charge a longer rectangle works for sufficiently large volumes. No fixed gap persists from this argument at zero charge.

This excludes an exactly common axial slope in that projected finite-energy sense even with infinitely many oscillator levels. The certified minimum discrepancy is smaller than the protocol's 1% numerical alarm. The result neither quantifies the actual discrepancy to 1% nor rules out a different cone in the full orbital theory. A branch need not be a stable, isolated particle in the infinite system. [Perturbative challenge](radiation.md).
