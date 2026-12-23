# Does the constraint produce gravity?

## The signal and the source

In the adiabatic point limit the static energy source is the derivative of the relaxed mass. Holding the two conserved labels fixed gives

$$
a=\frac{M'}M=\frac{y^2-x^2}{y^2+x^2},\qquad
M''=M(2-a^2)>0,\qquad
\boxed{a^2+v_{\perp}^2=1}.
$$

Here $v_\perp=-2xy/(x^2+y^2)$ is the signed speed of the traveling *out-of-plane* ripple along the loop, in units of $c$. There is also a static branch. The formula follows from [the two worldsheet stresses](model.md). A loop with a one-way light-speed ripple has no linear scalar charge. A measured traveling speed of .8 implies $|a|=.6$. The direction of the scalar force also needs the sign of the imbalance. This relation is tied to the quadratic action and the specified normalization of strain.

The positive massless field gives, at large separation in an externally fixed background,

$$
\nabla^2\delta\phi=\sum_i a_i M_i\delta_i/F^2,\qquad
V_{12}=-\frac{a_1a_2 M_1M_2}{4\pi F^2r}.
$$

Like signs attract and opposite signs repel. $F$ is a separate assumed normalization. Measuring one interaction would fix $F$ only after specifying the labels and background. No absolute $G$ was used to score the signs or normalized acceleration. There is one scalar wave. No massless spin-two constraint, universal lensing, or two tensor polarizations follow from winding conservation. [0441](../LAW-0441/README.md) and [0442](../LAW-0442/README.md) remain relevant constraints.

## What happens to the homogeneous field?

Unlike the positive unbalanced source in [0450](../LAW-0450/model.md), a winding and its phase charge compete. For a single common nonzero ratio $|Q/N|$, all rest masses minimize at $\phi_*=\tfrac12\ln|Q/N|$. Even the equilibrium mass $M_*^2=8\pi\mu |NQ|$ is nonzero. The issue is that its first derivative vanishes.

The claim is stronger than an argument for a uniform trial field. Take a connected periodic or no-flux volume with prescribed source centers. To avoid singular self-evaluations let $\phi_i$ be the field averaged over each normalized finite source. Vary

$$
\mathcal E=\tfrac12 F^2\int|\nabla\phi|^2d^3x+\sum_i M_i(\phi_i).
$$

Use $\phi-\phi_*$ as the test variation. At any static extremum,

$$
0=F^2\int|\nabla\phi|^2d^3x+\sum_i M_i'(\phi_i)(\phi_i-\phi_*) .
$$

Every term is nonnegative by strict convexity. All contributions vanish and the only static solution is the neutral constant field. The leading $1/r$ force is gone. This proves uniqueness of that equilibrium, **not relaxation to it** in a conservative system. It holds in the stated adiabatic source model, not for arbitrary colliding or excited strings. Loops with a pure single charge have no finite individual minimum in the homogeneous field.

With mixed charge ratios the constant variation gives $\sum M_i'=0$. Nonzero sources then require both signs. [64 numerical equilibria](loop.log) on a periodic 16-site field verify the two results. Alternating $(2,1)$ and $(1,2)$ gives $\phi=\pm.1724556$ and opposite source derivatives of magnitude .6898225 in the simulation units. The field test is one-dimensional because the argument uses only positivity and the constant kernel of the Laplacian. A static homogeneous gas held at fixed number densities would screen a weak test source with $m_\phi^2=\sum n_i M_i''/F^2$. That is not a derivation of the gas dynamics or a cosmology.

A boundary value at infinity, another external source, finite field potential or background expansion changes the argument. An infinitesimally thin string with nonzero source per length $\lambda_s$ has a logarithmic near-field energy per length $\lambda_s^2\log(R/r_c)/(4\pi F^2)$ in the linear regime. A physical transverse core, smearing or renormalized tension is necessary for a charged self-field. The supplied theory has none. The classical sector energies in [data.md](data.md) are for weak or frozen backreaction. No finite nonperturbative charged mass including this self-energy is claimed.

### Two limiting checks

**Quantum residue at neutrality, exploratory.** With a canonically normalized free fluctuation $\varphi=F\delta\phi$, point interactions $\chi_i\varphi^2/2$, $\chi_i=M_i''/F^2$, and subtracted self-energies, the connected second-order Euclidean term is

$$
V(r)=-\frac{\chi_1\chi_2}{2}\int\frac{dt}{[4\pi^2(t^2+r^2)]^2}
=-\frac{\chi_1\chi_2}{64\pi^3r^3}.
$$

Here the assumptions are zero temperature, weak point couplings, no medium mass and distances large compared with the sources. The residual force goes as $r^{-4}$. Neutrality removes the one-scalar Newton pole without excluding every residual interaction.

**Radiation when biased, exploratory.** Allow a small circular breathing perturbation $\delta R/R_*=d\cos(\Omega_R t)$ in a weak external bias. At fixed conserved labels the instantaneous integrated source is $(AR+B/R)B'/(HR)$, so its linear change is $-M'd\cos(\Omega_R t)$. The ring radius is not small compared with the wavelength divided by $2\pi$. Keeping the phase across the source changes the outgoing scalar amplitude by $J_0(s)+sJ_1(s)$ with $s=\sin\theta$ at $\Omega_R R_*=1$. The $J_1$ term comes from motion of the source points. The massless outgoing-wave flux, averaged over a cycle and divided by the oscillation energy $Md^2/2$, gives

$$
\Gamma_E=\frac{a^2 M\Omega_R^2}{4\pi F^2}
\int_0^1 [J_0(s)+sJ_1(s)]^2 dz,\qquad s=\sqrt{1-z^2}.
$$

The integral is **1.30915137**, checked by independently differentiating the angular phase integral in [loop.py](loop.py). This is a conditional leading vacuum result with outgoing boundary conditions and no backreaction during one cycle. The scalar flux drains the radial excitation while preserving the winding. It cannot be used as a measured particle width.

## Could varying the tension repair the clock?

Let $t=\partial_\phi\ln\mu$ and $k=\partial_\phi\ln K$ be arbitrary local slopes in the same quadratic family. At the relaxed endpoint the log slopes of mass and radial clock are $(t+ka)/2$ and $(t-ka)/2$. Agreement requires $ka=0$. For different unbalanced species the stiffness mechanism must switch off at first order. A slope in the common tension can still give a universal scalar charge in an externally maintained background. In a closed static box the integrated source again cannot have one strict sign. This identifies the obstruction and avoids silently introducing a support that does the required work.
