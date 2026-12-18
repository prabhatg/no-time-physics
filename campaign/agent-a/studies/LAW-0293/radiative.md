# Does universal dispersion survive electromagnetic interactions?

**Result at one insertion.** In the [shared model](shared.md) keep one massless Dirac species in the loop and decouple the scalar, gravity and reference fluctuations. Use Euclidean momentum shells well above m and below Λ, with bare low-energy speeds set equal at matching. Write $c=-1/(2\Lambda^2)$, $J=(M_{\rm hi}^2-M_{\rm lo}^2)/(16\pi^2)$. In the subtraction prescription below,

$$\delta v_e=\frac53 e^2 c J,\qquad \delta v_\gamma=\frac{11}3 e^2 c J,\qquad
v_e-v_\gamma=\frac{e^2}{16\pi^2}\frac{M_{\rm hi}^2-M_{\rm lo}^2}{\Lambda^2}.$$

These are leading local kinetic coefficients at order $e^2/\Lambda^2$. They omit mass-dependent logarithms, higher insertions, additional species and higher loops. The [exact algebra](loop.py) checks two gauge reductions, a Pauli trace and the heat coefficients. Functional matching and the regulator choice are analytical inputs. The result is a Wilsonian sensitivity, with independent dimension-four counterterms allowed. It is **not a regulator-independent prediction for the measured speed**.

## Electron

Use Feynman gauge, $d_p=\sigma\cdot p$ for one chirality, $K_p=i p_0+d_p+c d_p^3$. The second chirality gives the same coefficient on its external line. Multiply the Euclidean photon propagator by $R(h)=e^{-h/M_{\rm hi}^2}-e^{-h/M_{\rm lo}^2}$ with $h=k_0^2+|\mathbf k|^2$. This subtraction gives $\int R(h)/h=J$ with measure $d^4k/(2\pi)^4$. Keep loop momentum on the photon. With $l=k+p$, $A_0=i$, $A_i=\sigma_i$, the vertices without e are

$$V_0=i,\quad V_i(p,l)=A_i+c[(|\mathbf p|^2+|\mathbf l|^2)A_i+d_p A_i d_l].$$

The free photon correction inside $R/h$ is $-2c|\mathbf k|^2(|\mathbf k|^2\delta_{ij}-k_i k_j)/h$. Compute the inverse two-point correction from seagull minus $V_\mu K_l^{-1}V_\nu$ contracted with the propagator. The contact term contracted with δ is $c\sum_i(A_i^2d_p+A_i d_l A_i+d_p A_i^2)$. Differentiating in the external momentum at zero includes the derivative of the propagator denominator. For the fermion insertion use $\partial_c K_l^{-1}=-S_l d_l^3 S_l$ with $S_l=(i l_0+d_l)^{-1}$. Project by half the Pauli trace with $A_j^\dagger$.

[Angular integrals](loop.log) in units $e^2cJ$ use $\langle x^n\rangle=(3/2)_n/(2)_n$ with $x=|\mathbf k|^2/h$. Rows below are temporal and spatial inverse kinetic corrections.

| Contribution | Feynman time | Feynman space | Coulomb time | Coulomb space |
|---|---:|---:|---:|---:|
| Fermion insertion | −5/4 | −5/4 | −3/4 | −5/4 |
| Vertex pair | 3 | −17/6 | 2 | −5/3 |
| Photon insertion | −15/8 | 5/8 | −15/8 | 5/8 |
| Seagull | 0 | 5 | 0 | 10/3 |

The spatial minus temporal difference is 5/3 in both. Coulomb gauge uses instantaneous $D_{00}=R/|\mathbf k|^2$ with transverse spatial projector and the same magnetic correction. Omitting the contact term fails the comparison. The contraction with longitudinal momentum reduces by $k\cdot V=K_l-K_p$ and the seagull second difference to $K_p-K_p S_l K_p$ under even integration. Its linear term is speed independent.

## Photon

For the determinant use a covariant proper-time shell $M_{\rm hi}^{-2}<s<M_{\rm lo}^{-2}$ and both chiralities. This defines a subtraction on the Dirac loop, distinct from the photon propagator subtraction. With $d=\boldsymbol\alpha\cdot\boldsymbol\pi$, $\pi=-iD$, expand $(D_\tau+d+c d^3)^\dagger(D_\tau+d+c d^3)$ to first order. The insertion in the trace is $-sc(2d^4-[D_\tau,d^3])$ against the undeformed heat kernel. The real effective action has prefactor $+\tfrac12\int ds/s$.

For a constant magnetic field, the spatial heat kernel is proportional to $s^{-3/2}x\coth x$, $x=seB$, obtained by summing Landau levels and the two spin shifts. Apply $-2sc\,\partial_s^2$ to its magnetic quadratic term proportional to $s^{1/2}$. This gives relative change $c/(2s)$. For electric field along z in Euclidean signature write $x=seE$, $v=1/(2s)$, $v_z=v x\coth x$. The time-z oscillator gives orbital factor $x/\sinh x$ and spin factor $\exp(x\alpha_z)$. The mean spatial fourth moment is $8v^2+4vv_z+3v_z^2$. The commutator is $eE(\alpha_z\pi^2+2d\pi_z)$. Hence after dividing by the free trace $4/(4\pi s)^2$, the insertion before multiplying by −sc is

$$\frac{x}{\sinh x}\left[2\cosh x(8v^2+4vv_z+3v_z^2)-\frac{x}{s}\sinh x(2v+3v_z)\right]
=v^2(30+20x^2/3+\cdots).$$

The ordinary quadratic heat term is $x^2/3$ for either field. Thus the relative electric change is $-5c/s$. Integrating with the stated normalization gives half the magnetic minus electric wavefunction correction, $11 e^2 c J/3$.

## What this check excludes

In this prescription the induced difference for $e^2=4\pi/137$ and $\sqrt{M_{\rm hi}^2-M_{\rm lo}^2}/\Lambda=0.01$ is $5.81\times10^{-8}$. Equal bare dispersions alone do not protect equal kinetic terms. The time foliation admits independent electric and magnetic terms and a separate fermion spatial kinetic term. Gauge invariance relates currents to propagation but permits all these operators. Changing only the determinant's squared shell span by a factor 5/11 cancels the displayed difference. The finite matching counterterm must transform if the physical theory is to be held fixed. This [Z3 rival](gates.log) is a scheme change, not a protective symmetry. The sign can also change with extra charged matter.

For illustrative tolerances of $10^{-15}$ and $10^{-20}$, without cancellation the respective shell fractions would have to be below $1.31\times10^{-6}$ and $4.15\times10^{-9}$. The [instrument discussion](records.md) explains why a speed-only tolerance need not apply to the full dispersive model. Compare the general radiative concern in [Collins et al.](https://arxiv.org/abs/gr-qc/0403053). A Lorentz-invariant regulator and action in the undeformed control protect a common speed. No equivalent protection has been demonstrated here.
