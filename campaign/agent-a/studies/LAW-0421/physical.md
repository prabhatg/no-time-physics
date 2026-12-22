# Physical audit · A common charge still needs a light link

The reviewer received Agent B's prompt and LAW-0420, including its ideal spectral formula. [Independent calculation](physical.py) and [output](physical.log) use analytic plane waves and deterministic quadrature. These are controls, with no primary experimental scores.

## What gravitates in a warm cavity?

Use signature −+++ and the renormalized, vacuum-subtracted **total** matter tensor. In a stationary, localized, isolated state conservation gives $\int T^{ij}d^3x=\int\partial_k(x^i T^{kj})d^3x=0$. The surface term vanishes. Thus $-\int T^\mu{}_\mu d^3x=E$. The zero-momentum trace charge of a transition divided by its energy difference is the same as for either rest state. An anomaly contributes to this tensor. Counting it again as an independent interaction changes the model. A common rescaling cancels from a local dimensionless clock ratio. Compare [Hui and Nicolis](https://arxiv.org/abs/1009.2520) and the [general independent couplings](https://arxiv.org/abs/1007.2792).

For example, confine isotropic radiation with energy U in a box. Its classical trace vanishes. Its integrated spatial trace U requires an opposing integrated stress −U in the walls. Together they carry the entire energy including wall energy. Moving energy from an internal battery to the radiation at fixed total energy changes no soft monopole. Importing energy from elsewhere requires accounting for the donor, transport and recoil. Any apparent missing radiation charge obtained by omitting the walls tests an open subsystem. No analogous cancellation is guaranteed at finite wave number, during switching, or for appreciable gravitational binding.

## A direct substitution fails even with universal coupling

Take a weak plane perturbation $ds^2=(1+2u)(-c^2dt^2+d\mathbf x^2)$ with $u\propto\exp(i\mathbf k\cdot\mathbf x-i\omega t)$. Ideal instantaneous clock response, geometric optics, no other fields. For separation $s\mathbf n$ put $x=\omega s/c$, $v=ck/\omega$, $t_*=v\cos\theta$ along the link, $D=e^{ix}$ and $F=e^{it_*x}$. Null coordinate travel times at fixed endpoints are unchanged. A receiver compares a delayed emitter phase against its local phase. The one-way response is $D-F$ for endpoints held at fixed coordinates. A free endpoint obeys $\dot{\mathbf V}=-c^2\nabla u$, so $\mathbf n\cdot\mathbf V/c=t_*u$ in the driven solution, dropping constant velocities. The extra Doppler term is the projected emitter velocity at emission minus the receiver velocity at reception. Hence the two free responses, both referred to the same reception time, are

$$
 h_{AB}=(1+t_*)(D-F),\qquad h_{BA}=(1-t_*)(DF-1).
$$

This is a probe calculation. See [Nakao et al.](https://arxiv.org/abs/gr-qc/0006079) for related scalar interferometer responses. Coordinate holding requires an external actuator and is a mathematical control. For isotropic massless waves the leading power $\langle|h|^2\rangle/x^2$ is **1/3** for ideal simultaneous $1-F$, **4/3** for held and **8/15** for free. Each derived wave response can be applied linearly to the symmetrized scalar covariance. Inserting the raw one-way power into LAW-0420 at $s=r$ would give **.910557** or **.776969** per unit residue, versus **.646447**. The check integrates $x^2 K_0(x)$ times half the power with factor $2/\pi$, and independently uses its normalized cosine transform $(1-2a^2)/(1+a^2)^{5/2}$ at phase slope a. The discrepancy concerns the choice of record. The static potential and mass spectrum did not change.

## An ideal repair with counterpropagating light

At each positive frequency use c=1 and write brackets for the angular average integrated with $k\,d\rho$ over accessible modes. Set $A(x)=[\cos(t_* x)]$, $N=A(0)$ and $B=[1-t_*^2]$. The real reciprocal cross spectrum divided by twice the local normalization factor (Planck time squared in SI with k in frequency units) gives

$$
 C(x)=[\operatorname{Re}(h_{AB} h_{BA}^*)/2]
      = A(x)+A''(x)-B\cos x .
$$

Thus for $J(x)=\int_0^x\sin(x-y)C(y)dy$ the equal-time half-difference needed by LAW-0420 is

$$
 n_\Delta=N-A(x)=N(1-\cos x)-B x\sin x/2-J(x).
$$

At $L=2\pi n$ this reduces exactly to $-J(L)$, even for a mixture of scalar masses. For other x use $N_L=-J(L)$ and $B_U=-2J(U)/U$ at $U=L+\pi/2$. Isotropy implies $A(z)=\int\omega\sin(vz)d\rho/z$. Given a separately bounded $W=\omega\int d\rho$ on accessible modes, the truncation error is at most

$$
 W\left[(1-\cos x)/L+x|\sin x|/U^2\right].
$$

Uniform absolute error $\epsilon$ in C adds at most $\epsilon[(1-\cos x)L+x|\sin x|+x]$ since $|\delta J(z)|\le z\epsilon$. The script checks the identities and bounds on a three-speed mixture.

This trades an ideal local record for simultaneous reciprocal reception records and a **scan of separations**, with interpolation errors included in the error budget. The first node at 1 Hz already requires about 300,000 km. The scan assumes a stationary isotropic ensemble, initial velocity control, synchronized files, calibrated independent clocks and links, and removal of correlated laser, motion and readout noise. Free bodies cannot be repositioned at no cost. This linear response neither supplies a quantum detector of the symmetrized vacuum spectrum nor bounds the controller variance, backreaction or lost preparations. A passive ground-state detector need not click. The transfer remains conditional even if the material vertex is exact.
