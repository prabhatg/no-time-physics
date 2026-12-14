# A pulse that supplies its own gravitational field

## Exact background, linear counterwave

Let $u=t-z,\ v=t+z$ and use $F_{ux}=f(u)$ in an orthonormal transverse basis. With no current inside the wave, no incoming traceless gravitational profile and constant background moduli,

$$ds^2=-du\,dv+dx^2+dy^2-\frac{f^2}{2M^2}(x^2+y^2)du^2.$$

Both electromagnetic invariants vanish. Thus $T_{uu}=f^2$ and $R_{uu}=-\nabla_\perp^2 g_{uu}/2=f^2/M^2$. A free trace-free harmonic profile could be added without altering the source. Its absence is a physical restriction. See [van Holten, Eqs. 5–14](https://www.mdpi.com/2218-1997/4/10/110). At zero field the ray separation stays fixed. A parallel pencil with entry radius R exits with radius $RJ$ and slope $R\,dJ/du$, where $J''=-f^2J/(2M^2)$ in u and initial data are $(1,0)$. A second initial radius $2R$ doubles both absolute readings. The central ray has zero transverse kick, while opposite offsets have opposite signed kicks. Transverse universality beyond the ideal plane is unproved.

Before the first focus transform to Rosen coordinates. The transverse metric becomes $J^2 e^h$, with $h_{xx}=-h_{yy}=h_+$ and $h_{xy}=h_\times$, and the pump component becomes $Jf$. A counterwave has vector amplitudes $a_x,a_y$. For either polarization write $D=A$ or C, $h=\sqrt2 G/M$ for its tensor component. Expanding the [reduced action](matching.md) including the density gives per polarization

$$\mathcal L_2=a_u a_v+J^2 G_u G_v-2\frac{f}{\sqrt2 M}JG a_v+2D f^2 a_v^2.$$

Subscripts u,v denote derivatives here. For a scalar $\phi$ the terms are $J^2\phi_u\phi_v+2B J^2 f^2\phi_v^2$. Set $\mathcal G=JG,\ \psi=J\phi$. Extra terms are total v derivatives. The start and end normalization is a flux normalization. A decreasing beam area changes the physical field amplitudes.

The linear constraint $R_{vv}=0$ removes the oscillatory area perturbation at nonzero v-frequency. The mixed uv constraint allows the longitudinal conformal perturbation to be set to zero. More directly [field.py](field.py) builds the connection, Maxwell density and stress and checks **all ten** Ricci equations through first order for this ansatz. It verifies that no additional metric perturbation is needed for these modes. It does not classify all solutions. The uu term vanishes using $a_{x,u}=Jfh_+/2-2Af^2 a_{x,v}$. The xy and xx equations give $\partial_u(JG)=-fa/(\sqrt2 M)$ on the oscillatory branch. Co-propagation is a separate null control. Parallel fields depending only on u remain null and have no such counterwave phase.

For a supplied carrier $e^{-i\omega v}$, define the dimensionless coordinate $\xi=u/L$, mixing $g=Lf/(\sqrt2 M)$, $k=g^2$, $K=\int k\,d\xi$ and

$$a=4\omega M^2 A/L,\quad c=4\omega M^2 C/L,\quad b=4\omega M^2 B/L.$$

Now denote the photon amplitude by z. For the x polarization the system is

$$\frac{d}{d\xi}\binom{z}{\mathcal G}=
\begin{pmatrix} iak &g\\-g&0\end{pmatrix}\binom{z}{\mathcal G},
\qquad \psi'=ibk\psi,\qquad J''=-kJ.$$

The other polarization replaces a by c. These equations are exact in the background strength for linear plane probes of this local truncation. Higher powers of S and P above quadratic have zero second variation on this pump. Higher derivatives, independent curvature operators, finite beams and unretained light fields can matter. The anti-Hermitian generator conserves $|z|^2+|\mathcal G|^2$. It is not a proof of global energy conservation for an externally prepared plane.

## A phase that survives conversion

Let U be the ordered evolution of a pair. Jacobi's determinant formula gives

$$\det U=e^{iaK},\qquad \mathcal Z=e^{-2ibK}\det U=e^{i(a-2b)K}.$$

No commutation of adjacent slabs is used. The sign of g drops out of the trace. A basis rotation at one end requires the corresponding phase calibration. The cancellation of a universal massive tensor contribution to $A-2B$ is precisely why the factor of two in the reference is valuable.

At constant g over length l, put $d=ak/2$, $\Omega^2=d^2+g^2$, $p=d\sin(\Omega l)/\Omega$, $q=g\sin(\Omega l)/\Omega$ and $s=\cos(\Omega l)$. Then $U=e^{idl}[(s+ip,q),(-q,s-ip)]$ in row notation. At $a=0$ the conversion is a rotation by $\int g\,d\xi$. For a uniform wave its squared amplitude is $1-J^2$. This agrees with linearizing the [Bell–Szekeres collision](https://arxiv.org/abs/gr-qc/0608087) about one weak wave. At nonzero detuning equal pulses followed by opposite pulses need not undo the conversion.

[834 slab products](slabs.csv) use 1, 2, 4 or 8 cells on a unit interval, $|g|=0,.3,.8$ and every sign word. The zero-field words duplicate the same physical null. Matrix exponentials and the explicit product, unitarity, beam transfer, order reversal and two-rail phase agreed to within $1.66\times10^{-15}$ in this run. The balanced words below have the same intensity profile **and zero net signed area**.

| Signs at magnitude .8 | Photon to tensor probability | Width ratio | Relative phase |
|---|---:|---:|---:|
| ++−− | 0.236715 | 0.696707 | 1.920 rad |
| +−+− | 0.043970 | 0.696707 | 1.920 rad |
| +−−+ | 0.043563 | 0.696707 | 1.920 rad |

For rotating transverse $\mathbf g=(g_x,g_y)$ let $G$ have rows $(g_x,g_y),(-g_y,g_x)$, and $\mathbf j=(-g_y,g_x)$. The four-channel generator has photon block $i(a\mathbf g\mathbf g^T+c\mathbf j\mathbf j^T)$, upper right G, lower left $-G^T$ and zero tensor block. Subtract four scalar phases. The lift of the remaining phase is $(a+c-4b)K$. In [the rotating test](rotation.csv), at the reference mass an extra universal tensor term changes conversion from 0.12965 to 0.16525 but leaves 3.84 rad unchanged. Unequal overlap moves the phase to 4.48 rad. See [code](rotation.py) for the conventions. These lifts require branch information beyond a single fringe.

A hierarchy example in units of the reference mass has $M=10^{13},\ \omega=.001,\ \omega L\simeq1.05\times10^{14}$ and $q|f|/m^2<8\times10^{-6}$. A gap above the carrier, small gradients, smooth switching and long coherence are still assumed. For unitary propagation a change of the ordered map in operator norm is at most the integral of the generator difference, by varying the ordered product. This controls smoothing and bandwidth in the model. It does not certify the supplied .02 radian instrument budget. The infinite plane has infinite total energy. Per unit transverse area the pump supplies $\int f^2du=2M^2K/L$. A physical aperture needs return fields and diffraction analysis. See the [zero-area caution](https://arxiv.org/abs/2109.06313).

## Adversarial extension with dynamical moduli

A spatially constant axiodilaton need not be frozen dynamically. In the unmixed constant-mode limit the [IIB action, Eq. 2.3](https://arxiv.org/abs/hep-th/0105097) gives $-M^2|\partial\tau|^2/(4\tau_2^2)$. With D3 Maxwell normalization $Z=\tau_2/\tau_{2,0}$, the canonical real mode is $\chi=M\ln Z/\sqrt2$. Thus $|\lambda|=|M Z'/\sqrt2|=1$. Its axion partner couples through P. The first variation of $Z(\chi)S$ mixes photon and scalar even though the unperturbed source for $\chi$ vanishes. With a choice of field sign one polarization has generator

$$\begin{pmatrix}iak&g&\lambda g\\-g&0&0\\-\lambda g&0&i(r_\chi k-d_\chi)\end{pmatrix}.$$

The last diagonal permits an independent stress response and a gap. Eliminating a heavy mode instead shifts A by $Z'^2/(2m_\chi^2)$ at tree level. These are alternatives. The observed two-channel block V need not be unitary. Its determinant equals $\det U_3\,U_{33}^*$, where U now includes the modulus. For ++−− at .8, with $r_\chi=d_\chi=0$, the [extension](moduli.py) gives

| Coupling | Phase error | High | Low | Missing |
|---|---:|---:|---:|---:|
| 1 | −0.05849 rad | .75652 | .12887 | .11461 |
| 3 | −1.18256 rad approximately | .22663 | .36235 | .41103 |

The motivated unit coupling fails the phase budget but still favors high. Coupling three is an effective-theory attack, not an inferred compact value. The port probabilities use $(1+|z|^2\pm2\,\mathrm{Im}(ze^{-1.065i}))/4$ with $z=\det V\,e^{-2ibK}$. Unreturned amplitude counts as missing. [Full table](moduli.csv) · [six-mode and leakage checks](moduli.log).

**Repair under a testable restriction.** For a massless extra channel with zero diagonal, only $(\mathcal G+\lambda\chi)/\sqrt{1+\lambda^2}$ mixes. The orthogonal combination stays fixed. Rotating back gives $\det U_3=(1+\lambda^2)\det V-\lambda^2 V_{11}$. When conversion is nonzero $|V_{11}|^2+(1+\lambda^2)|V_{21}|^2=1$ calibrates the magnitude of λ. This is tomography using coherent visible amplitudes, not a deterministic single-event operation. Nonzero diagonal phases or changing the active direction break that simplification. With both axiodilaton modes and rotating polarization, a six-channel determinant removes the off-diagonal mixing if all six ports are accessible. Four scalar reference phases and two free reference factors then suffice for zero diagonal shifts. Independent modulus phases remain observable nuisances. The six-mode test at unit coupling recovers the full phase while the four-mode block errs by −.123 rad.
