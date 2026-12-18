# Does a magnetic field expose the displaced mirror?

[Prediction](flux-plan.md) · [script](field.py) · [log](field.log)

**Yes in the hard projection, with a symmetry qualification.** For one unit of flux a particular magnetic inversion protects at least four channels at every longitudinal momentum, two in each direction near zero. A probe confined to the first layer sees mainly one. Changing two transverse Wilson lines at fixed flux removes every exact crossing on the tested torus. This tests the projected kinetic operator of a charge-one component in an external background. It does not assume independent fermion number is a microscopic symmetry of the removed interaction. The probe can be taken in a diagonal traceless charge generator with other components balancing the charge.

## Analytical index

Use integer coordinates $(x,y)$ modulo even L, and a variable longitudinal momentum k. The covariant shifts act by $T_i f(a)=U_i(a)f(a+e_i)$. Set $B=2\pi m/L^2$, $U_y=e^{iBx}$ and $U_x=1$ except on $x=L-1$ where $U_x=e^{-iBLy}$. Every elementary plaquette carries phase $e^{iB}$. Put $c_i=(T_i+T_i^\dagger)/2$ and $s_i=(T_i-T_i^\dagger)/(2i)$. In the projected slab there are N A layers and $N-1$ B layers. Write

$$
H(k)=H_\perp(z)+\sin k\,\Gamma,\qquad z=1-\cos k,\qquad
\Gamma=\operatorname{diag}(\sigma_z,-\sigma_z).
$$

The diagonal blocks of $H_\perp$ are $\pm(\sigma_xs_x+\sigma_ys_y)$. The A-from-B block has entries $(2+z-c_x-c_y)\delta_{ij}-\delta_{i,j+1}$. Thus $\{H_\perp,\Gamma\}=0$ even when the shifts do not commute. In particular $H^2=H_\perp^2+\sin^2 k$.

The orbital inversion
$$
(Pf)(x,y)=e^{-iBLy\,\mathbf1_{x\ne0}}f(-x,-y)
$$
satisfies $P^2=1$, $PT_iP=T_i^\dagger$ by substitution including the seams. At the four fixed points its phases are $1,1,1,(-1)^m$. The operation $C=P\sigma_z$ commutes with both $H_\perp$ and $\Gamma$. The two spin components give $\operatorname{tr}\Gamma=0$ but
$$
\operatorname{tr}(C\Gamma)=2[N-(N-1)]\operatorname{tr}P=2(3+(-1)^m).
$$
In the $C=\pm1$ sectors the difference of the two $\Gamma$ dimensions is therefore $\pm(3+(-1)^m)$. The transverse operator maps the two signs of $\Gamma$ into one another within each sector. A dimension surplus forces at least that many unpaired null vectors of the surplus sign. For odd m this gives at least two modes each at $E=+\sin k$ and $E=-\sin k$ for all k. At $k=0,\pi$ the velocities are $\Gamma\cos k$ on the kernel. The signed flow cancels at each crossing. At zero field the bound gives four per sign. Restoring the missing B layer makes this index vanish. This index depends on fixed points and the projection. It is not a continuum Landau degeneracy formula.

## Exact rank and interval weight test

For $L=6,N=4,m=1$ the $\Gamma=+$ rows and $\Gamma=-$ columns of $H_\perp$ give a square matrix Q of size 252. Include a competing background by multiplying $(U_x,U_y)$ by $(e^{i\theta_x/L},e^{i\theta_y/L})$. The plaquette flux stays fixed. Twice Q has entries in $\mathbb Z[\zeta_{72}]$ in both runs. Sending $\zeta_{72}$ to 2 modulo 433 is valid because 433 is prime and 2 has order 72. A nonzero minor after reduction certifies a nonzero complex minor.

| Transverse twists | Rank at k = 0 | Rank at k = π | Zero-energy multiplicity per endpoint |
|---|---:|---:|---:|
| (0, 0) | 250 | 250 | 4 |
| (π/6, −π/6) | 252 | 252 | 0 |

The modular lower bounds match the index upper bound or full rank. Since $H^2\ge\sin^2 k$, the twisted finite transverse system has no zero anywhere. Numerical minimum absolute energies **at the two endpoints** are $7.58\times10^{-6}$ and $1.77\times10^{-5}$. There is no size-independent gap claim.

For each untwisted sign, use pivot rows and columns of the certified minor and solve for a kernel basis Y with two free coordinates. Let $Y_1$ denote its first A layer. The eigenvalues of $(Y^\dagger Y)^{-1}Y_1^\dagger Y_1$ are the invariant extremal weights of the surface projector on this kernel. Complex ball arithmetic at 128 bits encloses their values. The following rounded entries have absolute error below $10^{-7}$.

| k | Γ | Small weight | Large weight |
|---|---:|---:|---:|
| 0 | −1 | 0.0002599 | 0.9926490 |
| 0 | +1 | 0.0122855 | 0.0122855 |
| π | −1 | 0.0000227 | 0.0093869 |
| π | +1 | 0.0002330 | 0.0002330 |

The dominant first-layer response is a negative-slope channel at zero. A first-layer selection can hide its compensators. The numerical last-layer weights at zero are 0.75082 for both positive-slope modes and up to 0.93475 in the negative sector. Last-layer and first-layer weights are diagonalized separately. Reversing the flux exchanges the two signs at zero. The large first-layer weight increases to 0.99764 and 0.99903 for L = 8 and 10 in the numerical runs with one flux quantum. The field strength decreases in this comparison.

These flux, velocity and localization tests use an imposed lattice, Hamiltonian time and fixed link phases. No physical length, time unit or anomaly cancellation follows from the surface weights. No finite interaction or quantum gauge average was tested here.
