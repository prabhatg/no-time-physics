# What actually leaves a neutron encounter?

## Charge and energy

One event removes one neutron and two units of dark charge. It changes the ball. Treating it as an indefinitely reusable catalyst would violate the ledger. In the heavy-ball limit $W=m_n+M_Q-M_{Q-2}\simeq m_n+2\omega$. The remnant takes recoil. For large isolated balls at marginal stability against antineutron emission with negligible additional parity cost, $W\le 2m_n\simeq1.879$ GeV. This is not a universal maximum if that channel is forbidden, if the difference is finite or if the assumed mass bound fails.

At $S=0$ the one-$\chi$ channel to a remnant of unchanged internal parity vanishes. The vertex still allows

$$
 n+Q\longrightarrow (Q-2)+\chi+S_{\rm outgoing}
$$

or an odd bound excitation instead of an escaping S. With $w=1.056715$ and $m_S=\mu$ in vacuum, $m_n+2\omega>m_S$. Both charge and momentum can balance, including back-to-back emission. A disappearing neutron need not make pions. The light fields can carry away most of W. In a nucleus there may be a nuclear hole and secondary emission.

## A finite-ball rate per coupling

Choose the LAW-0465 reference charge as a **test object**. It was a proxy for charge in one wavelength cube, not a predicted population. Use the real-scalar eigenmodes on that background and the low-energy coupling $C_n=\beta_n/\Lambda^5$ to a unit-normalized chiral neutron bilinear. Absorb matching and running into $\beta_n$. For illustration use $0.012\,{\rm GeV}^3$, the scale of a [lattice three-quark matrix element](https://arxiv.org/abs/0806.1031). This is not a determination of the Wilson running, operator basis, nuclear correction or UV completion. We use the same cutoff in both regimes and set any additional matching factor to one.

In the transparent Born limit replace the charged pair by $F^2 e^{-2i\omega t}/2$ and keep S as a quantum field. Approximate the initial neutron by a plane wave at rest, average its spin, ignore the change in profile over two charge units and neglect kinetic recoil of the heavy remnant in energy. Normalize the S modes by $\int |\psi|^2 d^3r=1$ in a large box. For massless $\chi$ the spin-averaged factor is $m_n p$ for a single chiral vertex with $p=W-E_j$. The phase-space integral of the golden rule gives

$$
\sigma v_{\rm rel}=\frac{|C_n|^2v^4}{\mu^2}
\sum_{\ell,j;\,E_j<W}\frac{p^2}{8\pi E_j}\,4\pi(2\ell+1)
\left|\int dr\,r\,u_{\ell j}(r)\,\frac{f^2(r)}2 j_\ell(pr)\right|^2 .
$$

Inside the sum all energies and lengths are in $\mu$ units. $u$ is the normalized radial mode of $L_0+\ell(\ell+1)/r^2$, and $j_\ell$ a spherical Bessel function. The volume factor converts a single incoming plane-wave rate to $\sigma v_{\rm rel}$. The v outside the sum is the field scale. The mode expansion includes continuum states and resolves why a local cross section times a geometric area is insufficient.

For $m_n/\mu=2.4$, [contact.py](contact.py) gives the dimensionless sum **10.3122** at box size 50, radial step 0.025 and $\ell_{\max}=55$. A coarser calculation gives 10.3135. Only $6.58\times10^{-6}$ of the sum in absolute units is from bound levels. The lowest mode alone contributes $1.33\times10^{-9}$. Emitting a fast spectator with a low bound mode has a small spatial overlap. With the potential turned off, direct integration of the free Fourier transform gives 9.39907 versus 9.40082 from the box. This checks normalization within the plane-wave treatment. [Results](contact.log). The calculation does not cover a mixed interior, an incident bound neutron, strong trapping or a coherent incident nucleus.

## Match hot and cold conditionally

Use $T_c/T_s=1/2$, $v=19.0093$ GeV, $\mu=0.391486$ GeV, complete capture, no symmetric residue, the stated initial charge and no stored sterile chemical potential. The resulting $Q_{\rm phys}=3.012$ million, $M_Q=1.284$ million GeV, half-density radius 3.11 fm and $W=1.76694$ GeV. With $u=2\mu(E/Q)/m_p=0.90861$ the old reference abundance requests $\tau=0.27249$, hence $\Lambda=3.163$ TeV **by inverse fitting**. The old 20.6% is not a transferable prediction. The fitted value tests what this setup would imply, conditional on the inherited approximations.

Assume all local dark matter at $0.4\,{\rm GeV/cm^3}$ is in these identical balls at speed $10^{-3}c$. This density and speed are design inputs. Use $n_Q=\rho/M_Q$, and $N_n=6.022\times10^{33}$ oxygen neutrons in 22.5 kilotons of water. The free-neutron proxy is $N_n n_Q \sigma v_{\rm rel}$, with speed restored to cm/s.

|Cutoff|Free-neutron cross section at that speed|Reactions per water year|
|---|---:|---:|
|3.163 TeV, inverse fit|$4.91\times10^{-57}$ cm²|$8.72\times10^{-15}$|
|4 TeV, control|$4.70\times10^{-58}$ cm²|$8.34\times10^{-16}$|
|8 TeV, control|$4.59\times10^{-61}$ cm²|$8.14\times10^{-19}$|

Even in a cubic kilometer of ice the illustrative rate is $3.57\times10^{-10}$ per year before cuts. A 30 m water transit has mean $3.95\times10^{-30}$ interactions. Actual signatures depend on recoil, the oxygen spectral function, vetoes, geometry and light yields. No in-medium attenuation, rare larger-ball population, relativistic shower or stellar capture calculation is supplied. These rates cannot establish universal survival. [Rate ledger](observe.log).
