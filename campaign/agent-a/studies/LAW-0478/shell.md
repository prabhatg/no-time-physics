# Independent challenge and a spatial test for a finite-range mediator

I received the three-channel model, proposed orientation trace, separate reversible source and force derivative, without fitted data. This is an exploratory mathematical design. [Independent evaluator](shell.py) · [Output](shell.log).

## A magnetic rival even with field and force records

For precession in cycles/s use signed magnetic slopes g, universal rigid rotation vector 1 and axial transfer a. Only one linear contrast survives arbitrary common field and rotation, proportional to $(g_2-g_3,g_3-g_1,g_1-g_2)$. A third independent nuisance spans the remaining direction. Reciprocity alone does not save it. An ordinary magnetic interaction also has a reciprocal force.

Here is an exact static Maxwell witness against finite **line scans**, subject to unbounded spatial imperfections. Use overlapping probe distributions consisting of a common uniform sphere with weight $1-η$ and a small species-specific uniform sub-ball of weight η displaced along the scan by $d_i$. These can be actual spin distributions, not only readout gains. They respond identically to all uniform calibrations. In a ball free of magnetic sources, a harmonic Cartesian field component averages over a sphere to its value at the center. Thus the effective magnetic frequency shift is

$$g_i[(1-η)B(z)+ηB(z+d_i)].$$

Choose distinct nodes for all finite stations and their offsets. Set the central field and derivative zero. For any desired shift $a_i X(z)$ prescribe $B(z+d_i)=a_i X(z)/(ηg_i)$ and the corresponding derivative. Hermite interpolation produces a polynomial magnetic field component on the axis, so both the raw vector and the radial derivative match. This construction accepts any desired finite values from a Yukawa model. The exact code tests it using rational inverse-cube values and slopes for illustration. It is potentially expensive. In that witness the field at a midpoint grows enormously. Independent field mapping and spatial bounds can exclude it.

To see that Maxwell's equations allow it locally, integrate the axial polynomial once to a scalar potential with the required minus sign. Extend every monomial $z^l$ by its regular solid harmonic $r^l P_l(z/r)$. Their gradients realize the axial field. For a transverse component use a potential with on-axis transverse derivative prescribed. One explicit construction is $Φ(x,y,z)=-x F(z)+x^3 F''(z)/3!-x^5 F^{(4)}(z)/5!+⋯$, a terminating harmonic series for any polynomial F. Repeat with y. Each reversible source component can excite a separate linear pattern of exterior multipoles. The force is the derivative of the same bilinear magnetic energy when actual spin densities are translated with the support and held fixed. An externally controlled winding requires measuring the reaction on its support. Independent conjugate force measurement on a physically isolated source and a complete load audit restrict this implementation. A single rigid point magnetic dipole cannot choose arbitrary patterns. Extra winding responses, shifted densities and lack of a field envelope are the price of the witness. The trace free property of the Hessian of a *single* harmonic scalar kernel does not impose zero trace across independently transduced source orientations.

## Four spherical averages in place of a line scan

A stronger test holds the source axis and the analysis axis fixed. Translate the detector without rotating it. Average the signed reversal contrast over detector-center positions on spheres of radii nR around one off-source reference point, n=1 to 4. Require the entire swept volume, including the finite kernels, to be in a homogeneous current-free region for the ordinary quasistatic field and source-free for a candidate mediator. Exclude moving magnetic boundaries. Assume invariant linear spin sampling and the same translated kernels. Work in free space with a static mediator inverse length m. Every Cartesian component of a screened Hessian obeys $(∇^2-m^2)X=0$ there, including after a fixed finite-volume average. For magnetic fields m=0. The spherical mean A satisfies $A''+2A'/r=m^2A$ by the divergence theorem. Regularity yields the exact scalar transfer $A(r)=A(0)\sinh(mr)/(mr)$. Distinct species profiles do not spoil this identity if each is translated rigidly.

With one mass and any additive harmonic background, write $A_n=H+S\sinh(nx)/(nx)$ with x=mR. Use $Q_n=nA_n$, $Q_0=0$, $V_n=Q_{n+1}-2Q_n+Q_{n-1}$. The harmonic contribution vanishes. Since $V_n=2S(\cosh x-1)\sinh(nx)/x$,

$$
 V_2=2\cosh(x)V_1,\qquad
 V_1(V_3+V_1)=V_2^2 .
$$

Fit x on shells 1–3 only, requiring a resolved V₁ and $V_2/(2V_1)>1$ within the uncertainty model. Shell 4 is a held-out prediction. For same-sign spectral contributions the determinant on the left minus the right is $4\sum_{i<j} V_{1i}V_{1j}(\cosh x_i-\cosh x_j)^2\ge0$. Signed contributions need not obey this. A true massless exchange is also removed. The method cannot reject source-correlated environmental changes, interfaces or a different screened force with the same mass. A force derivative satisfies the same recurrence if the source translates rigidly and only separation matters.

The simple magnetic-null observable $V_1=2(A_2-A_1)$ has standard error $2\sqrt2 σ$ at independent equal shell errors σ. At R=λ/4 its expectation is 0.06348 times the central candidate. A two-sided 1% Gaussian cut with 99% power needs σ below 0.00458 times central signal before bias. The fourth-shell relation involves correlated differences. Fit all records with propagated covariance and use a blind holdout or a calibrated likelihood, never plug a noisy V₁ into a denominator near zero.

A finite design needs a calibrated bound on angular aliasing. Suppose the scalar magnetic residual has RMS ≤M on a larger concentric sphere of radius b, and $r=4R/b<1$. A positive normalized angular rule exact through degree t integrates the low harmonics. Expand the rest in real spherical harmonics orthonormal under normalized surface measure. Cauchy–Schwarz and the addition theorem bound the error on each inner sphere by

$$M r^{t+1}\sqrt{[(2t+3)-(2t+1)r^2]/(1-r^2)^2}.$$

Use at least t+1 equally spaced azimuths and $\lceil(t+1)/2\rceil$ Gauss–Legendre nodes in cosine latitude. At r=1/2 and M one million times the central signal, 578 ideal positions per shell suffice for 0.001 of that signal per shell. This example requires the source farther than b plus the extended probe support. Position and field errors, retained shield effects, screened-signal quadrature errors and drift need separate budgets. Without an outer bound even a finite shell grid can be faked.
