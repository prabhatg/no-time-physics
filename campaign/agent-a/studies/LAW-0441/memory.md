# Hypothesis of directional memory

[Prediction locked before propagation calculations](gate.md) · [Kernel evaluator](memory.py) · [Stability and quadrature output](memory.log)

**Postulate.** The same spread in the number of hops required to return to a port sets the spectrum of times for a directional stress to relax. Make one copy of that spectrum for each strain gradient. A deformation initially loads the memory. Once it has relaxed, only the ordinary static stiffness remains. This proposes a specific coefficient and frequency dependence beyond linear GR.

Use the three active directions of [LAW-0440](../LAW-0440/growth.md). Assume common ticks with mean duration $h=a/(c\sqrt6)$ and use $t/h$ as the mean number of hops. With uniform measure on the Fourier cube $[-\pi,\pi]^3$, let $\mu$ be the distribution of

$$
\lambda=1-\tfrac13(\cos k_1+\cos k_2+\cos k_3).
$$

A continuous-time unit-rate walk has return weight $p(s)=\int e^{-s\lambda}d\mu=e^{-s}I_0(s/3)^3$ at count $s$. This Poissonizes the axial walk. The integrated return $\chi_0=\int d\mu/\lambda=1.516386059$ includes launch. It equals the discrete visit sum. The threshold one in 0440 remains a choice. Recurrence in lower dimensions prevents this finite DC normalization there.

## Accounting for the energy

For each gradient component $e$ (with speed absorbed into the gradient) define $p_\lambda=e-\lambda q_\lambda$ and use

$$
h\dot q_\lambda=p_\lambda,\qquad
\sigma=e+\int p_\lambda/\lambda\,d\mu,\qquad
W=\frac12 e^2+\int\frac{p_\lambda^2}{2\lambda}\,d\mu .
$$

Then $\dot W=\sigma\dot e-h\int\dot q_\lambda^2d\mu$. Kinetic energy and this storage balance input work when heat is credited to a reservoir. Apply the common positive normalization from the tensor action. On a fixed graph the equation is $\ddot H=-B^T\sigma+j$ with $e=BH$. It preserves vacuum transverse constraints in a uniform medium. The model needs a bath rest frame and identical relaxation on the two shears. There is no derivation of the heat reservoir's gravitational field, recoil, thermal noise or graph growth cost.

For $e^{-i\omega t}$, $z=-i\omega h+0^+$, the complex modulus is

$$
M(z)=1+\chi_0-\chi(z),\qquad
\chi(z)=\int\frac{d\mu}{\lambda+z}.
$$

The imaginary part of $M$ is negative for positive frequency. The DC value is one. The high-frequency limit is $1+\chi_0$, giving continuum front speed $1.586312c$ if extended without a cutoff. It has a causal retarded response in the bath frame. It fails a strict microscopic common light cone. A low-frequency group advance cannot by itself measure this front.

## Why a Planck-scale tick has a measurable consequence here

Near zero $\lambda\simeq |k|^2/6$, so the density is $6^{3/2}\sqrt\lambda/(4\pi^2)$. Integrating $z/[\lambda(\lambda+z)]$ against that density gives

$$
M(z)=1+C\sqrt z+O(z),\qquad C=\frac{6^{3/2}}{4\pi}.
$$

The remaining part of the measure contributes $O(z)$ after subtracting the leading infrared density. Equivalently $p(s)$ falls as $s^{-3/2}$. The total returns converge but their mean time diverges. More generally for spectral dimension $2<d_s<4$ and a smooth power-law density, the leading modulus scales as $z^{d_s/2-1}$. Thus **the spectral dimension predicts the propagation exponent** $d_s/2$ and the ratio of loss to the magnitude of the phase advance is $\tan[\pi(d_s-2)/4]$. This needs the chosen coupling to slow modes. A vanishing coupling at zero changes the exponent.

For an outgoing wave $e^{ikr-i\omega t}$, take $k=\omega/(c\sqrt M)$ with positive attenuation. Write $b=C/(2\sqrt2)$. Relative to ordinary propagation the leading transfer is

$$
\frac{\widetilde H}{\widetilde H_0}=\exp[-(1+i)X],\qquad
X=b\frac{D}{c}\omega^{3/2}\sqrt h .
$$

The group time shift is $-3X/(2\omega)$. The propagation formula holds for a fixed emission waveform or a ratio between two radii in the wave zone. In a homogeneous point-source Green function the extra prefactor $1/M$ creates a common phase of order $\sqrt{\omega h}$. Its derivative **diverges** at zero. The old single-pair raw phase ruler is therefore lost. Dividing transfers from the same source to two calibrated probes cancels this common factor. Taking the zero-frequency phase slope of the remaining propagation factor yields the range difference divided by c. Unmatched detector or source responses can spoil this cancellation.

**Count-only form.** In the uniform far field, write $K$ for the static dimensionless inverse Laplacian at the separation and $\Omega$ for radians per mean tick. Then $D/a\simeq1/(4\pi K)$ and

$$
X\simeq\frac{b\sqrt6}{4\pi K}\Omega^{3/2}.
$$

For differential ranging use the difference of the inverse responses. This predicts a dimensionless attenuation from static visits and a clock count without a meter or second. It requires a common counting law, an independently calibrated source strength or visit probability with its local return factor, a phase standard and wave-zone geometry. Arbitrary waiting times between the same records change the spectrum. A global time parameter and an ordinary three-dimensional lattice with the same memory give identical records.

The numerical evaluator uses $1-e^{-zt}$ in the return integral, rotates the Laplace contour by π/4 and π/6 for convergence and sums in log time. Beyond $|t|=10^5$ it uses the large-argument Bessel expansion. Beyond $10^7/(\omega h)$ it integrates the first two static tail terms. The two contours agree within relative $10^{-7}$ on the specified grid. This tests numerical stability, without a rigorous quadrature error certificate. The propagation code evaluates the complex wavenumber by rationalizing the small difference from unity.

## Three physical costs and an exact rival

1. **Independent memory.** A single spatial diffusion field shared across the graph responds at wave vector $k$ with a single rate $\lambda(k)$. It does not integrate over the whole spectrum. For example its excess modulus with the same modewise DC subtraction is $z/[\lambda(k)(\lambda(k)+z)]$, singular along $\lambda(k)\propto\omega^2$ in the infrared. The proposed rule assumes separately addressable return channels, or an equivalent local relaxation spectrum. This is the largest missing link in the emergence argument.
2. **Storage.** Equilibrium $q=e/\lambda$ has divergent unweighted squared norm even though the weighted energy is finite. A periodic finite bath needs its constant mode removed or anchored. A gap changes the low-frequency excess to $z\int\lambda^{-2}d\mu$ and attenuation to $f^2$. For an internal periodic cube of side N, $\lambda_{\min}\simeq(2\pi)^2/(6N^2)$. At 100 Hz require $N\gg4.76\times10^{20}$ in each direction for a literal cube, more than $10^{62}$ sites per link. A small set of effective filters can approximate a finite band only by specifying their rates.
3. **Irreversibility is unidentified.** For $\mathrm{Re}\,z>0$ partial fractions give
$$
\frac{z}{\lambda(\lambda+z)}=\frac2\pi\int_0^\infty
\frac{z^2}{u^2+z^2}\frac{du}{u^2+\lambda^2}.
$$
Each term is a reversible oscillator $h^2\ddot x=u^2(e-x)$ with output $e-x$ and positive energy proportional to $[(e-x)^2+(h\dot x/u)^2]/2$. Quiet initial modes and the continuum retarded limit reproduce **both** attenuation and phase exactly. Fundamental erasure is unnecessary. A finite bath can return energy later. The code checks two interior complex arguments.

## Failure of the inherited discrete update

Apply the old leapfrog step h to the wave and trapezoidal updates to memory. At the largest cubic lattice eigenvalue the amplification factor $y<-1$ obeys

$$
y+y^{-1}-2+2[1+\chi_0-\chi(2(y-1)/(y+1))]=0 .
$$

The left side tends to $-4+2(1+\chi_0)>0$ at $-1^-$ and is negative at minus infinity. The root is −2.26528. The bare implementation is unstable. No observational success can rescue that update.

**Exploratory repair.** Use step $\delta=h/2$ while keeping the memory time h. For one interval write bars for means and Δ for differences. Use $\Delta q=\delta\bar p/h$, $\Delta p=\Delta e-\lambda\delta\bar p/h$, with the wave force at the central node. A half-step energy is

$$
E=\frac{\|\Delta H\|^2}{2\delta^2}+\frac{e_+e}{2}+
\int\left[\frac{p_+p}{2\lambda}-\frac{\delta}{8h}(p_+^2-p^2)\right]d\mu
$$

with component sums understood. Its change is $-\delta/(8h)\int[(p_++p)^2+(p_-+p)^2]d\mu$ without drive. Completing squares gives kinetic energy plus $\bar e^2/2-(1+\chi_0)(\Delta e)^2/8+\int[1/(2\lambda)+\lambda\delta^2/(8h^2)]\bar p^2d\mu$. Thus $\delta^2\|B\|^2(1+\chi_0)<4$ suffices. With $\|B\|^2=12c^2/a^2$ the half step passes. A 512-mode example checks the energy balance and decay. Two computational updates per memory time are now required. This repair preserves the leading forecast while giving up the simplest one-event clock.
