# One source for static exchange, radiation and loss of coherence

[Report](README.md) · [Original proposal](principle.md) · [Channel construction](channel.md) · [Reproduction](replay.md)

## 1. Fix the static interaction first

LAW-0113 used static spherical matching. Spherical symmetry suppresses the tensor radiation we now want to test. Keep only its weak-load cross energy $-G a u/b$. Move to a 3+1-dimensional flat background with signature $(-+++)$, exterior inertial time, $c=1$, retarded propagation and no incoming classical waves. The only gravitational charge in this proposal is the full conserved symmetric stress tensor, including apparatus and supports. The test is linear in field amplitude, at leading order in $G$. No claims about nonlinear gravity or field self-coupling follow.

Assume a simple Lorentz invariant massless pole with momentum-independent, parity-even couplings to conserved sources. Longitudinal terms contract to zero. Between $T$ and $U$ only the two contractions

$$
K(T,U)=A T_{\mu\nu}U^{\mu\nu}+B T^\mu{}_\mu U^\nu{}_\nu
$$

remain. The static calibration fixes $A+B=1$. An explicit proposed equation for a representative of the response up to longitudinal terms is

$$
\Box h_{\mu\nu}=-8\pi G(A T_{\mu\nu}+B\eta_{\mu\nu}T^\rho{}_\rho),\qquad
S_{\rm int}=\tfrac12\int h_{\mu\nu}U^{\mu\nu}\,d^4x .
$$

Use the outgoing solution, $2G$ times the spatial integral of the bracket divided by distance at retarded time. The sign yields attraction. At $A=2,B=-1$ this is linearized Einstein response in harmonic gauge. An added trace response can be realized by a conformal scalar. We assume reciprocity and no other poles. These restrictions exclude screening, momentum-dependent form factors, composition dependence and extra massive modes at the outset.

For a null momentum along z, conservation sets $T^{0\nu}=T^{z\nu}$. Time and longitudinal terms then cancel in the residue. With $X=T^{xx},Y=T^{yy},Z=T^{xy}$,

$$
K(T,T)=\frac A2[(X-Y)^2+4Z^2]+\left(\frac A2+B\right)(X+Y)^2.
$$

For Fourier components use squared moduli. Independent shear and transverse trace tests require $A/2\ge0$ and $A/2+B\ge0$. Write these coefficients as $1-q$ and $q$. This proves $0\le q\le1$ for a positive radiation residue. **If** there is no scalar response, $A=2,B=-1$ follow uniquely in this class. Static attraction alone cannot impose that null. A free scalar with the same static normalization is an explicit rival.

For a resting source $h_{00}=2GM/r$ and $h_{ij}=(1-2q)h_{00}\delta_{ij}$. Thus the post-Newtonian spatial coefficient is $\gamma=1-2q$. The first-order excess light time is proportional to $h_{00}+h_{nn}$ along an unperturbed ray. Relative to the tensor prediction, the light response is $L=(1+\gamma)/2=1-q$. A resting clock at this order reads the same static redshift for the whole family. A traceless source, including classical electromagnetic radiation in vacuum, also tests the tensor coefficient directly.

## 2. Stress conservation and the wave measurement

For localized matter, integrate stress conservation by parts twice to obtain $\int T^{ij}d^3x=\ddot I_{ij}/2$ with $I_{ij}=\int x_i x_j T^{00}d^3x$. A specific realization of a time-dependent second moment perturbation $Q$ uses a normalized compact smooth profile $\rho$,

$$
\delta T^{00}=\tfrac12 Q_{ij}\partial_i\partial_j\rho,\qquad
\delta T^{0i}=-\tfrac12\dot Q_{ij}\partial_j\rho,\qquad
\delta T^{ij}=\tfrac12\ddot Q_{ij}\rho .
$$

Each divergence vanishes identically, the monopole and dipole perturbations vanish and $\delta I=Q$. This signed perturbation needs a background and a driving system. It is no demonstration of positive matter with a specified equation of state. A compensating support with the opposite complete perturbation gives exactly zero. Moving energy locally at fixed monopole need not cancel an actual changing quadrupole.

Use source size much shorter than a wavelength and range $R$ much larger than a wavelength. At retarded time $u=t-R$, a plane wave along z gives

$$
(h_+,h_\times,h_b)=\frac{G}{R}\big((1-q)(\ddot Q_{xx}-\ddot Q_{yy}),2(1-q)\ddot Q_{xy},q(\ddot Q_{xx}+\ddot Q_{yy})\big).
$$

A free short x arm measures $(h_b+h_+)/2$ as fractional length change, the y arm $(h_b-h_+)/2$, a 45-degree arm $(h_b+h_\times)/2$. The differential x−y reading cancels breathing. The common mode and an independent reference are essential to using the spherical null. A plus-polarized wave that happens to be in a detector null is another reason to use several orientations. The calculation contains neither near-field tides nor interferometer noise.

The flux normalization follows from the same linear response. For a harmonic real source, use cycle-averaged work $\tfrac12\int T^{\mu\nu}\dot h_{\mu\nu}$ with the retarded kernel. The dissipative part uses $\sin(\omega r)/r=\omega\langle e^{i\omega\mathbf n\cdot\mathbf r}\rangle_{\mathbf n}$. This gives $G\omega^2/2$ times the sky-averaged residue of the complex stress amplitudes. Converting complex amplitudes to real mean squares and substituting $\ddot I/2$ gives $G/4$ times the average residue of $D=I'''$ on the transverse plane. The same formula integrates pulses by Fourier decomposition. This excludes independent, invisible dissipation channels.

Let $d=\mathrm{tr}D$, $F=D:D-d^2/3$ and $P_{ij}=\delta_{ij}-n_i n_j$. The averages of $n_i n_j$ and four direction components are the isotropic delta tensor divided by 3 and the three delta pairings divided by 15 respectively. Expanding $2\mathrm{tr}(PDPD)-(\mathrm{tr}PD)^2$ gives mean $4F/5$. Expanding $(d-nDn)^2$ gives $2F/15+4d^2/9$. Hence

$$
\frac{P_{\rm rad}}{G}=(1-q)\frac{F}{5}+q\left(\frac{F}{30}+\frac{d^2}{9}\right).
$$

For an orbit with the same conservative dynamics the predicted luminosity ratio is

$$
B_{\rm orb}=L+(1-L)\left(\frac16+\frac{5\langle d^2\rangle}{9\langle F\rangle}\right).
$$

The orbit solver uses dimensionless Kepler shapes. Physical power carries the factor $G^4\mu^2 M^3/(a_{\rm orb}^5 c^5)$ for reduced mass $\mu$. The shape variables set no physical binary speed. The GR comparison is $(32/5)(1+73e^2/24+37e^4/96)/(1-e^2)^{7/2}$. The transverse projection and source identity follow standard [weak-field wave theory](https://arxiv.org/abs/0903.4877).

## 3. A transfer to quantum interference

An additional hypothesis assigns each outgoing linear oscillator the vacuum state before driving. A classical source displaces those oscillators by amplitudes $\alpha$. The magnitude of the overlap of two conditional coherent states is the product of $\exp(-|\Delta\alpha|^2/2)$. By linearity the difference displacement comes from the **difference** of the branch stresses. With vacuum energy subtracted its energy per mode is $\hbar\omega|\Delta\alpha|^2$. Thus

$$
X=-\log V=\tfrac12\int_0^\infty\frac{dE_{\rm diff}(\omega)}{\hbar\omega}.
$$

Frequency is angular frequency, $\hbar=.0001$ is supplied, and a thermal initial state multiplies the integrand by $\coth(\hbar\omega/(2k_BT))$. Reversing one branch against the other quadruples the exponent relative to the same pulse against zero. Static dressing, other environmental losses and work-store records must match between branches for this isolated factor to be observable. For context see [Danielson, Satishchandran and Wald](https://arxiv.org/abs/2112.10798). A suitably chosen classical random phase reproduces a visibility. A test of quantization would need more.

Take two difference sources $Q=f(u)I_3$ and $Q=f(u)\,\mathrm{diag}(1,-1,0)$ with exactly the same scalar history. Their coefficients of $G(f''')^2$ are $q$ and $(6-5q)/15$. Define $R_V=X_{\rm sphere}/X_{\rm plus}$. Eliminating the common spectrum, distance-independent normalization, action scale and coupling gives a simultaneous prediction

$$
R_V=\frac{15(1-L)}{1+5L},\qquad
B_{\rm circular}=\frac{1+5L}{6},\qquad
B_{\rm circular}R_V=\frac52(1-L).
$$

This dimensionless relation ties three observations with very different instruments. It does not determine Planck's constant. It survives any common spectral weighting, including the same temperature in all modes. Replace the traceless pulse by an xx pulse, let supports alter one spectrum, or choose another radiation residue independently of light and it fails. The main open question is whether the needed pair of conserved stress histories can be built and measured with negligible extra records.
