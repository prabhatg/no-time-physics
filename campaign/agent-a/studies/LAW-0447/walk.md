# A local rule with exactly two lossless channels

## What is supplied

Use a cubic array, a common update cycle, a handed order of three orthogonal directions, two-state complex amplitudes, and ordinary superposition. Cell spacing is $\ell$, step duration $\tau$, and $c=\ell/\tau$ is a low-momentum calibration. Assign spinor transformation under rotations. Each register holds the permutation-symmetric part of $n$ labels, with $n=2$ for a candidate electromagnetic field and $n=4$ for the gravitational candidate. This choice supplies the spin representation. The rule is intended to select polarizations inside it. There is no spacetime metric in the update, but substantial spatial and temporal structure is given.

Each step shifts one label by ±1 along each axis according to the two eigenspaces of that axis' Pauli matrix. In spatial Fourier variables $p_i=k_i\ell$,

$$
V=e^{-ip_z\sigma_z}e^{-ip_y\sigma_y}e^{-ip_x\sigma_x}
=\cos\theta\,I-i\sin\theta\,\hat r\cdot\sigma,\qquad
\cos\theta=\prod_i\cos p_i+\prod_i\sin p_i .
$$

Return the symmetric part to storage. Route the orthogonal part to distinct fresh outputs, with no postselection or rescaling. For the isometric embedding $H$ whose column j is the uniform normalized sum over strings with j ones, set $U=V\otimes I$, $K=H^\dagger U H$, $L=(I-HH^\dagger)UH$. Then $K^\dagger K+L^\dagger L=I$. A closed system simply repeating U has every eigenvalue on the unit circle. Lossless port separation and fresh storage are resources. Conserved positive squared norm of all records is not a positive Hamiltonian for gravitating matter. Even the sign of quasienergy requires branch information.

## Polarization selection and the main obstruction

The chosen label is equivalent to each of the others between symmetric states. Thus with $J=\sum_a\sigma_a/2$,

$$
K=\cos\theta\,I-\frac{2i}{n}\sin\theta\,\hat r\cdot J,\qquad
|\lambda_m|^2=1-\left[1-(2m/n)^2\right]\sin^2\theta.
$$

At noncentral V only $m=\pm n/2$ survive forever. For four ports the survivors carry phases $\exp(\mp i\theta)$ and transform by twice the angle under rotation about $\hat r$. The same phases propagate for two ports. The finite-momentum axis need not equal $\hat p$. At small p, $\hat r=\hat p+O(|p|)$. Thus the spin-two sector approaches the desired two helicities. [Full product-space test](ports.py) verifies compression, norm accounting and spectra for both n over 64 random momenta. At the eight corners with components 0 or π, and the eight points with components ±π/2, V is central and every storage state survives. These are explicit extra lattice modes.

**The order of limits defeats the physical claim.** For a wave of W hops on an axis, take W cycles, one period of the extreme branch. Unwanted intensities relative to launch are

|W|Helicity ±1|Helicity 0|
|---:|---:|---:|
|8|.02328|.00391|
|32|.39584|.28889|
|128|.79347|.73451|
|512|.94381|.92579|

Their limit is one. At fixed physical flight length D the attenuation exponent is $(1-4m^2/n^2)D\ell k^2$ to leading order. For 100 Hz, 40 Mpc and the [benchmark cell](#an-observational-falsifier), the unwanted helicity-one exponent is only $2.33\times10^{-22}$. It propagates at half the limiting speed. A sufficiently late readout at fixed lattice momentum is a different experiment from propagation at fixed physical wavelength. A detector that never couples to a contaminant cannot establish its absence.

**General bound.** Suppose a translation-invariant finite-range passive update has a fixed finite-dimensional stored space and $K(0)$ is unitary on the entire space. Then $F(p)=I-K^\dagger K$ is analytic and positive semidefinite with $F(0)=0$. Every quadratic form has a minimum there. By polarization all first derivatives vanish. Uniformly near zero $0\preceq F\preceq C|p|^2I$. Iteration bounds the surviving fraction below by $(1-C|p|^2)^N\ge1-NC|p|^2$ when the factor is positive. No normality or commutation is needed. For $N=O(1/|p|)$ all states survive asymptotically. Longer finite neighborhoods cannot fix this within these assumptions. A zero-momentum loss acting inside an irreducible rotational spin-two multiplet and commuting with rotations would damp all components equally. A gapped auxiliary sector, an exact source identity, a nonanalytic response or a different scaling limit needs a separate derivation. [Lean](Work.lean) proves the scalar survival bound and equality cases. The analytic matrix argument is separate.

## Clocks, masses and distance

One can read phase cycles, $\theta N/(2\pi)$, with an unwrapped reference and a counter. For a massive doublet mix stored V and its adjoint by $\exp(-i\mu\tau_x)$ after each update, with $\tau_x$ acting on the two copies. On an extreme channel $\cos\Omega=\cos\mu\cos\theta$. At small momentum $\Omega=\mu+|p|^2/(2\tan\mu)+O(|p|^3)$. Rest and curvature masses are proportional to $\mu$ and $\tan\mu$ in units $\hbar/(c^2\tau)$. The relative defects at .2 and .6 radians are **1.355% and 14.023%**, failing the 1% prediction. The input mixing angles do not explain masses. Retire the LAW-0446 cycle as a physical mass assignment. No observed triplet is claimed.

A return count can estimate axial distance in cells for an extreme massless packet of low axial momentum with a known reflector and negligible delay. A second ruler counts the nodes of a spatial interference pattern at fixed momentum, with no arrival-time readout. Both require the prepared graph or momentum reference. Off-axis phase, group speed, polarization and direction depend on the update schedule. Relational phase counts presuppose the microscopic cycle. A fundamental-time lattice and a fixed-metric medium reproduce these records. No absolute length, causal order or arrow is selected. The loss channel's arrow comes from its preparation.

## An observational falsifier

Identify the two positive-frequency photon helicities with the self-dual complex field and its conjugate, so the second branch uses $-\mathbf p$ before conjugation. Using independent same-frequency copies would remove this particular effect. For direction cosine product $P=\hat k_x\hat k_y\hat k_z$,

$$
\theta(\mathbf p)=|p|-P|p|^2+O(|p|^3),\quad
|\theta(\mathbf p)-\theta(-\mathbf p)|=2|P||p|^2+O(|p|^4).
$$

At fixed frequency the linear polarization rotates by $D\ell k^2 P$ up to handedness, half the relative phase. The same $D\ell k^2$ controls suppression. Along the body diagonal the leading unwanted helicity-one **intensity** exponent is $9\sqrt3/4$ times the rotation magnitude for equal wave number and path. For amplitude it is half that. This link depends on the schedule and detector convention.

The conditional [LAW-0446 calibration](../LAW-0446/theory.md) $\ell=\sqrt{4\pi}\ell_P=5.73\times10^{-35}$ m is an external benchmark. It is numerically below 1.14 µm, but the [older limit](../LAW-0445/fall.md) used another potential. In equatorial J2000 axes the approximate Crab direction (83.633°, 22.014°) gives $|P|=.03551$. The equivalent coefficient in $\omega_\pm^2=k^2\pm\xi k^3/M_{\rm Pl}$ is $|\xi|=2|P|\ell/\ell_P=.25174$ in natural units. Compare [Maccione et al., Eq. 8](https://arxiv.org/pdf/0809.0220), $|\xi|\lesssim6\times10^{-9}$ from broadband polarization, without using their stronger intrinsic-angle inference. This exceeds the scale by **42 million** and would require $\ell\lesssim1.37\times10^{-42}$ m under the same line-of-sight assumptions. This is a directional recast, without an instrument refit. The measurement was not a test of our graph. The assumed smooth intrinsic polarization and absence of compensating propagation effects matter. A coordinate plane with $P=0$ evades this sight line. The fixed order, frame, reality assignment and scale fail jointly.

The leading group-speed difference along the ray between a 100 keV photon and a 100 Hz extreme tensor packet is bounded by $2\ell(k_\gamma+k_g)/(3\sqrt3)=1.12\times10^{-23}$. This is inside [GW170817's timing interval](https://arxiv.org/abs/1710.05834) under the shared calibration. Equal dispersion at equal wave vector does not prove nondispersive propagation.

**Constructive alternative.** Reverse all shifts in order on the second step before a single projection. The coherent product $U_{\rm pal}=V(-p)^\dagger V(p)$ satisfies $U_{\rm pal}(-p)=U_{\rm pal}(p)^\dagger$ and $\cos\Theta=\prod_i\cos(2p_i)$. Compare with $V(p)^2$ using the same six translations before projection. The axial readings agree while the odd birefringence cancels exactly. This needs storage across two ticks. Projecting after each half generally changes the surviving subspace. The alternative retains even anisotropy, degenerate momenta and the long-wave selection failure.

[Raw output](ports.log) · [Matter sources](source.md) · [Laboratory discriminators](lab.md)
