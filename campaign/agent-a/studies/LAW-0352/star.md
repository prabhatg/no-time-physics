# A pressure-sensitive holdout for a relativistic star

[Solver and EOS data](star.py) · [All refinement levels](star.log) · [Why the branch was retired](records.md)

This conditional prediction uses a massless universal scalar with small constant Einstein-frame coupling α in the convention $\alpha^2=2\beta^2$ of [LAW-0351](../LAW-0351/gravity.md). Let $\delta\log A=\alpha^2\delta\chi$. Work at leading order in α on a GR star. The field equation in $G=c=1$ is $\Box\chi=4\pi(e-3p)$, where e includes rest energy. The background scalar profile must be kept when perturbing the metric. Exclude screening, spin, elasticity, magnetic fields, nonlinear scalarization and radiation reaction. [Mendes and Ortiz](https://arxiv.org/abs/1802.07847) describe the more general coupled mode problem. No observation of a monopole is asserted.

## Background and radial mode

Use the isentropic perfect fluid action $-\int\sqrt{-g_J}\,e(n)$ for conserved baryon labels. Pressure $p=n\,de/dn-e$ and $c_s^2=dp/de$ fix the adiabatic response. This is the zero-shear extension of the material description, with a separate high-density equation of state. Take [Read et al.](https://arxiv.org/abs/0812.2163) core fits and the [APR4 parameters](https://arxiv.org/pdf/1506.05473#page=6), with a simplified single crust. Here ρ is rest mass in g/cm³ and p is tabulated in dyn/cm².

|EOS|log₁₀ p at 10^14.7|Γ₁|Γ₂|Γ₃|
|---|---:|---:|---:|---:|
|SLy|34.384|3.005|2.988|2.851|
|APR4|34.269|2.830|3.445|3.348|

Use $p=K_i\rho^{\Gamma_i}$, core breaks $10^{14.7},10^{15}$. Match the first piece to $K_0=3.59389\,10^{13}$, $\Gamma_0=1.35692395$ at pressure equality. Divide p by $c^2$ before converting to geometric units. Choose constants $a_i$ in $e=a_i\rho+p/(\Gamma_i-1)$ by continuity from $a_0=1$. The adiabatic exponent is the equilibrium value, a significant approximation for composition-changing reactions. These fits approximate realistic nuclear models. They do not capture the true crust, thermal or composition uncertainties.

Write $ds^2=-N^2dt^2+L^2dr^2+r^2d\Omega^2$, $N=e^\nu,L=e^\lambda$, $L^{-2}=1-2m/r$, $g=\nu'$, $h=\log[(e+p)/\rho]$, $w=e+p$. The hydrostatic equations are
$$
m'=4\pi r^2 e,\quad g=L^2(m+4\pi r^3p)/r^2,\quad p'=-wg,\quad h'=-g.
$$
Match N to Schwarzschild time at infinity. Integrate in $\sqrt{h_c-h}$ and shoot for $M=1.4$ solar masses. With fractional radial displacement y and $z=\Delta p/p$, the linearized radial fluid equations in [first-order form](https://articles.adsabs.harvard.edu/pdf/1997A%26A...325..217G) become
$$
y'=-(3y+z/\Gamma)/r+gy,
$$
$$
z'=y\frac{w}{p}[\omega^2 r(L/N)^2+4g+rg^2-8\pi L^2rp]
+z[eg/p-4\pi rL^2 w].
$$
Use the regular center $z=-3\Gamma y$. Set $y_R=1$ per unit fractional surface motion, $z_R=-[4+Rg_R+\omega^2R(L_R/N_R)^2/g_R]$ from the regular limit. Match y and Lagrangian pressure at the crust interface, preserving them at every other join. Sound speed can jump. The lowest sign change in a .005/km frequency scan is refined by bracketing. The selected eigenfunctions have positive y at 201 samples per segment, consistent with a nodeless fundamental. There is no certified root count.

## A metric correction that survives the weak-coupling limit

Define $H=r^2N/L$, $W=r^2 L/N$, $B=r^2NL$, $S=e-3p$, $F=H\chi_0'$, $F'=4\pi B S$. The exterior static charge is $Q=F(R)$. The independent check $M=4\pi\int B(e+3p)dr$ implies $Q=M-24\pi\int Bp\,dr$. For displacement $r y e^{-i\omega t}$,
$$
\delta p=pz+rywg,\quad \delta S=\delta p(1/c_s^2-3),\quad
\delta\lambda=-4\pi r^2L^2wy,\quad
\delta\nu'=(2g+1/r)\delta\lambda+4\pi rL^2\delta p .
$$
Linearizing the **whole** wave operator gives
$$
(H\psi')'+\omega^2W\psi=4\pi B(\delta S+2S\delta\lambda)-F(\delta\nu'-\delta\lambda')\equiv J.
$$
These metric terms enter at the same order in α as the trace perturbation. Let u be the homogeneous regular solution with $u(0)=1$ and v the exterior solution $rv\sim e^{i\omega r_*}$, $dr_*/dr=L/N$. In the exterior,
$$
\psi=\mathcal A v,\quad
\mathcal A=\frac{\mathcal N}{H(uv'-u'v)},\qquad \mathcal N=\int_0^R u J\,dr .
$$
The signed numerator refers to outward displacement. Only the modulus of the outgoing transfer is evaluated. The independent physical reviewer derived the alternative integral
$$
\mathcal N=\int_0^R[-u'(rN/L+F)\delta\lambda
-u(16\pi Bp\delta\lambda+12\pi B\delta p+F\delta\nu')]\,dr .
$$
It uses $\delta e=-(r^3wy)'/r^2$ and integration by parts, with vanishing surface density and continuous interfaces. It removes differentiation of the metric perturbation. Agreement checks quadrature and normalization on the same background and mode. It is not an independent stellar code.

## Amplitude and power

For $Y=ru$ outside, derivatives now in tortoise distance, $Y''+(\omega^2-V)Y=0$, $V=2M(1-2M/r)/r^3$. Thus $E=Y'^2+\omega^2Y^2$ obeys $|(\log E)'|\le V/\omega$. At infinity the squared Wronskian modulus is $E_\infty$. Since $\int_b^\infty Vdr_*=M/b^2$, the amplitude modulus lies within the finite-endpoint value times $\exp[\pm M/(2\omega b^2)]$. [Arb calculation](star.py) encloses this exterior tail on rounded endpoints. It **does not bound the interior ODE, fit to nuclear matter or physical uncertainty**. The final intervals below are rounded outward.

For a small peak fractional motion d, $\langle P_\phi\rangle=\alpha^2\omega^2|\mathcal A|^2 d^2/2$ in this normalization. Use $F_{\phi,0}=\alpha^2 Q^2/R^2$ as the extrapolated far-field static scalar force scale between identical charges. It is not the force between stars in contact. The observable comparison is $\langle P_\phi\rangle/(cF_{\phi,0}d^2)$ in ordinary units. Take the small nonzero coupling limit. In GR both scalar signals vanish.

|EOS|R km|Frequency kHz|Max $c_s^2$ sampled|Q/M|Signed $\mathcal N/Q$|Amplitude / Q tail interval|Power ratio|
|---|---:|---:|---:|---:|---:|---:|---:|
|SLy|11.4602|3.01367|.396|.66726|.98582|1.55707–1.55711|.63517|
|APR4|11.0917|3.49250|.484|.65576|1.01779|1.69098–1.69103|.94242|

Refining relative tolerance from $3\,10^{-7}$ to $10^{-8}$ to $4\,10^{-10}$ and exterior radius from 25R through 50R to 100R passes both registered thresholds. The last two amplitude estimates differ by less than 2 ppm. The two numerator formulas agree within $10^{-8}$ at the final settings. Removing metric terms changes the numerator by +14.74% and +13.56% respectively. Relativistic pressure suppresses static charge by about one third. This is a conditional source test. A claim about a detected scalar, stellar population or unique high-density EOS would require substantially more data.
