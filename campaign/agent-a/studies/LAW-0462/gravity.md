# Can the same recoil supply Newton attraction?

## Hypothesis and conservation

Make a continuum extension in three supplied spatial dimensions. Mobile nodes have displacement **u**, dilation $w=\nabla\cdot\mathbf u$, and a dimensionless internal coordinate $\phi$ that can follow compression. Define $q_r=\phi+r(w-\phi)$. With positive coefficients take

$$
\mathcal L=\tfrac12\rho|\dot{\mathbf u}|^2+\tfrac12\chi\dot\phi^2
-\tfrac12 B(w-\phi)^2-\tfrac12\kappa|\nabla\phi|^2
-\tfrac12\mu|\nabla\times\mathbf u|^2+gJ q_r .
$$

The primary hypothesis is **r=1**, matter responds to dilation. The internal variable removes the cost of compatible uniform expansion. Only gradients then resist a long compression wave. The same softening that makes a long-range force possible makes a slow, strongly radiating mode. This is an added continuum action. The ring does not force its coefficients or its spin.

Use a regulated density $J=\sum m_A f_A(\mathbf x-\mathbf x_A)$ with smooth unit integrals, and add $\sum m_A|\dot{\mathbf x}_A|^2/2$ to the integrated Lagrangian. Here ρ is an inertial density, χ has units of density times length squared, B and μ are pressures, κ is pressure times length squared and g is a speed squared. Coupling to rest mass is assumed. It does not give a relativistic stress tensor for light or binding energy.

For isolated fields with vanishing boundary flux the Hamiltonian is kinetic energy of particles and fields plus the three positive elastic terms minus $\int gJq_r$. Its derivative vanishes. The field terms gain $\int gJ\dot q_r$, particle work is $\int g\dot J q_r$, and the interaction cancels both. For a moving externally prescribed density include driver work. The conserved spatial Noether momentum is

$$
P_i=\sum_A m_A\dot x_{Ai}-\int d^3x\,(\rho\dot u_j\partial_i u_j+\chi\dot\phi\,\partial_i\phi).
$$

Translation of all arguments, including the density profiles, enforces this result. Separately the displacement shift charge is $\int\rho\dot{\mathbf u}$. A pure dilation source exerts force density $-gr\nabla J$ with zero integral. It cannot absorb a net uniform shift kick in a closed box.

A concrete bridge to the ring is to replace each offset by $X_i=\mathbf e\cdot\int F_i(\mathbf x-\mathbf x_A)\mathbf u\,d^3x/\ell$ with unit integral, a supplied direction and lever ℓ. Use the ring potential and relative springs on these averages, with kinetic inertia now provided by the field. Common displacement by $\ell s\mathbf e$ plus the opposite y rotation conserves $\ell\mathbf e\cdot\int\rho\dot{\mathbf u}-\dot y^TDy$. The ring interaction now gives the previously missing direct force. A box of volume V pays at least $P_{\rm shift}^2/(2\rho V)$. Co-moving anchors retain spatial translation symmetry with particle recoil. Fixed anchors need support reactions. This bridge adds a coupling independent of g. A common charge alone does not fix G. The wave test below uses the homogeneous quadratic medium with no excited ring defects.

## Static elimination and its price

Complete the square in w at nonzero k, with localized sources in open space or the mean removed in a box.

$$
 w=\phi+rgJ/B,\qquad \phi(k)=gJ(k)/(\kappa k^2),\qquad
 \frac{gq_r(k)}{J(k)}=\frac{g^2}{\kappa k^2}+\frac{r^2 g^2}{B}.
$$

The minimized energy is minus one half the density contracted with this kernel. Two separated sources attract with $-Gm_1m_2/R$ for $4\pi G=g^2/\kappa$. The last term is contact only. In contrast, freezing φ leaves only local elasticity. Adding even $\eta\phi^2/2$ to the energy makes the range $\sqrt{\kappa/\eta}$. An exact free dilation is an assumption and a uniform density needs separate boundary treatment. The density interaction alone does not ensure stability against collapse.

There is also an infrared cost. Outside a spherical source $u_R\to gM/(8\pi\kappa)$ up to a decaying radial term. Translating its entire static profile slowly would give a kinetic mass contribution $\rho(gM/8\pi\kappa)^2(8\pi/3)R$ out to radius R, from the angular integral of $1-\cos^2\theta$. For the equal fronts below that is $GM^2\Omega^2 R/(6c^4)$. A rigidly boosted isolated static solution would have divergent inertia. A finite-age disturbance or radiating wake needs a separate solution.

## Modes, beat clock and ruler

Write $v^2=B/\rho,\ u^2=\kappa/\chi,\ \Omega^2=B/\chi$, $Q=k^2$, $y=\omega^2$. Two transverse vector components have speed $\sqrt{\mu/\rho}$ and do not couple linearly to J. The scalar response matrix and dispersion are

$$
 M=\begin{pmatrix}B-\rho y/Q&-B\\-B&B+\kappa Q-\chi y\end{pmatrix},
\quad D=Q\det M/(\rho\chi)=(v^2Q-y)(u^2Q-y)-\Omega^2 y=0.
$$

The two roots have sum $\Omega^2+(v^2+u^2)Q$ and product $v^2u^2Q^2$. One is gapped and one has $\omega\simeq uvQ/\Omega$. The latter is a scalar, with acceleration parallel to k. A mass probe sees a longitudinal tide $\partial_i\partial_j(gq_r)$. No helicity-two representation occurs. This ends the strong hypothesis at the mode test, even if we accept the angular charge in gate 1. Subsequent comparisons diagnose the failure.

For **equal** fronts $u=v=c$ the two positive frequencies are

$$
 \omega_{H,L}=(\sqrt{\Omega^2+4c^2k^2}\ \pm\Omega)/2,\qquad
 \omega_H-\omega_L=\Omega,\qquad \omega_H\omega_L=c^2 k^2.
$$

One beat cycle reads $2\pi/\Omega$. Separately, for a ring with nearest-neighbor gradient, N cells, and mode n, the inferred pitch is $2c\sin(\pi n/N)/\sqrt{\omega_H\omega_L}$. Test the difference on withheld modes and compare the inferred length with a survey. The general squared difference is $\Omega^2+(u-v)^2 Q$. Thus the clock comparison can fail independently. [Five modes](waves.log) recover the inputs in a synthetic replay. Changing c and pitch by a common factor leaves frequencies fixed. Rescaling all rates and the time unit leaves cycle counts unchanged. A clock made from the modes is operational, and neither unit is derived. A fundamental metric, a timed lattice with inferred separations and a relational description with the same phase records tie separately on clock and ruler likelihoods under matched induced priors.

## A static rival

For $z=\omega+i0$ and $X=c^2Q$ direct inversion at equal fronts gives

$$
 \frac{gq_r}{J}=\frac{g^2r^2}{B}+
 \frac{g^2}{2\chi}\sum_{s=\pm1}\frac{(1+s r z/\Omega)^2}{X-z^2-s\Omega z}.
$$

The response of w to the same source replaces the square by $(1+s z/\Omega)(1+s r z/\Omega)$ and $r^2$ in the contact by r. The reflected choice $r=-1$ reproduces every static source-to-source measurement including contact, both free dispersions and the beat. At $\omega=\Omega$, $c^2k^2=2\Omega^2$, the finite-k propagating residue of w in units $g/( \chi)$ per J is 2 versus 0. The other branch sits at k=0. This zero concerns radiation and the selected mode, not all near fields or the spatially uniform response. An independent static measurement of w itself can also resolve the contact sign. See [radiation](radiation.md) and [experiment](bench.md).
