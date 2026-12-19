# Paying for the kicks with a finite bath

[Forecast](bath-plan.md) · [Scattering law](bath.py) · [All preparations](bath.dat) · [Summary](bath.log) · [Gravity challenge](bath-gravity-plan.md) · [Focusing calculation](bath_gravity.py) · [Checks](bath_gravity.log)

## What is shared and what is added

A stable massive particle in empty Minkowski space cannot emit a positive-energy on-shell recoil while remaining on the same mass shell. In its rest frame even its final rest mass exhausts the available energy. A finite incident bath avoids this obstruction. It also supplies a frame, initial state, elapsed time, transverse area and momentum scale. This experiment only matches the **second moment** of the LAW-0336 count rule at an isolated atom. It does not implement that future-event search or derive a bath from an order.

For the Compton horizon the parent rate is $k(m)=\Gamma(5/3)(16/(5\pi))^{2/3}m^{17/3}\ell^{8/3}/(6\times62/75)$, with $\ell=1/(1.22089\times10^{19}\sqrt{g})$ GeV⁻¹ and g=11.545 or 18.419. The convention is variance $2kt$ per direction. Use N=7,478 sites each of mass m=21.424 GeV, M=Nm=160208.672 GeV. This rounds the earlier target cluster mass to an integer number of sites. The [sodium interference study](https://www.klaus-hornberger.de/pdf/nature2.pdf) motivates grating period d=133 nm, segment time T=.983 m/v, speeds 120 and 170 m/s. As before use triangular path separation with peak $b=2\pi T/(Md)$ and the illustrative floor .06 on first-harmonic visibility with unit initial contrast. This is a conditional screen, not a likelihood for the experiment.

## Binding, a local interaction and exact recoil

An isotropic pulse of massless scalar quanta at energy E hits a cold cluster. In its rest frame draw sites independently in a ball of radius 4 nm, then subtract the center. Quantize the internal displacements about these positions as harmonic relative modes of energy ω=.01 eV. Remove the common displacement. The internal ground-state oscillator projector in site space is $P_{ij}=\delta_{ij}-1/N$. This describes translation-invariant harmonic binding with a prescribed equilibrium configuration and an orientation average. It is an effective rigid frame with internal modes. Its all-to-all restoring constraint is not a relativistic theory of local binding. No atomic electronic spectrum, dissociation, nuclear structure or finite-temperature sodium chemistry is inferred.

Take a short-range probe-density interaction at each site, with scattering operator $\sum_j\exp(i\mathbf q\cdot\mathbf x_j)$. The angular kernel is stipulated in the weak, single-scattering approximation. For n internal quanta set Δ=nω, $u=\cos\theta$ and

$$
 E'=\frac{E-\Delta-\Delta^2/(2M)}{1+(1-u)E/M},\qquad
 q^2=(E-E')^2+2EE'(1-u).
$$

These follow by setting the final invariant mass to M+Δ. Reject closed channels. Each event conserves three-momentum by $\mathbf P'=\mathbf p-\mathbf p'$ and energy by $E=E'+\Delta+\sqrt{(M+\Delta)^2+q^2}-(M+\Delta)$. The low-rate resampling approximation takes each incoming cluster to be cold and nearly at rest. It omits feedback of earlier kicks on subsequent rates. The high-rate whole-body extrapolation is especially suspect. A finite bath cannot maintain this heating indefinitely.

Write $a=q^2/(2m\omega)$, $b_0=a(1-1/N)$ and $f=[3(\sin z-z\cos z)/z^3]^2$ with z=q times the radius. The oscillator correlation for each ordered pair is $\exp[-b_0+aP_{ij}e^{-i\omega t}]$. The diagonal phase factor is one, the mean off-diagonal phase factor f. Expanding the exponential gives

$$
S_n(q)=\frac{e^{-b_0}}{n!}\left[N b_0^n+N(N-1) f(-a/N)^n\right],\qquad
d\sigma_n=\sigma_0(E'/E)^2 S_n(q)\,du/2 .
$$

The independent and coherent phase controls use f=0 and f=1. At fixed q, summing lines gives $N+N(N-1)fe^{-a}$. The energy-weighted sum $\sum_n(q^2/(2M)+n\omega)S_n=Nq^2/(2m)$ follows by differentiating the generating function. This is a nonrelativistic sum rule at fixed transfer. The scored events use the distinct exact outgoing energies. The two sums are checked directly. In the scored range $a<.0094$ and lines through n=8 suffice for cold oscillators.

With the stipulated σ₀=10⁻⁴⁰ m², set incident rate times cross section $g_0$ so the one-site elastic kernel gives $6k(m)=g_0\int (E'/E)^2 q^2du/2$. Use that same flux for all three site models. Separately a rigid point object is given its own g₀ to match k(M). No calibration at the composite level enters the site models. All frequencies, elapsed times and spatial scales here are supplied.

## A finite count of trials

Let $dW=d\sigma/\sigma_0$, summing all open channels. Take $n_b=\lceil 2Tg_0 A_{beam}/\sigma_0\rceil$ independent trials in a beam aperture 10⁻⁶ m², uniform flight times, and $p=2Tg_0/n_b$. The unscattered probability is $1-p\int dW$. Each momentum transfer translates the cluster phase. Isotropy gives sinc(q times separation), and averaging over the two segments yields $1-D(z)=\mathrm{Si}(z)/z$ for z=qb. The predicted coherence factor is

$$
 V/V_0=[1-p\int D(qb)dW]^{n_b}.
$$

The finite binomial log attenuation agrees with its Poisson approximation within 10⁻¹² relative here. At small z, $D(z)\simeq z^2/18$, recovering the parent Gaussian exponent $2Tk_{CM}b^2/3$. At large z each event costs order one unit of log contrast. Sparse hard kicks and many weak kicks with identical k can give different fringe visibilities. The model averages an ensemble of phase factors. Detector acceptance, trajectories after a hard scatter, losses and switching are not simulated.

|Pulse E|Sphere exponent range|Maximum expected exciting events|A at 120 m/s, mean scatters|
|---|---:|---:|---:|
|1 eV|13.98–72.58|1.71×10⁻¹³|1299|
|10 eV|3.43–10.12|1.76×10⁻¹¹|12.78|
|30 eV|.422–1.154|1.46×10⁻¹⁰|1.247|
|100 eV|.0121–.0326|7.16×10⁻¹⁰|.03385|
|1 keV|1.34–3.60 ×10⁻⁶|8.09×10⁻¹⁰|3.73×10⁻⁶|

The formal sphere screen passes at 30, 100, 300 and 1,000 eV. The independent phase control passes throughout. All whole-body trials fail. At 100 eV for the first length and slower speed the Gaussian estimate is 8.84 versus .03256 for the finite collision law. At 1 keV the sphere deposits about 8.11×10⁻¹² eV per flight, almost all internal, while the soft 1 eV extrapolation deposits nearly the same total mostly as recoil. This redistribution tests binding and the sum rule simultaneously. It is an ensemble mean over rare events. The whole-body extrapolation cannot be treated as a Brownian process on the scale of individual fringes without checking momentum and loss.

### A necessary condition without the Gaussian assumption

For independent isotropic kicks with cap Q and this phase-only detection law,

$$ D(z)\ge .98\min(z^2/10^6,1),\quad
 -\log(V/V_0)\ge\frac{.98\,(12Tk)}{\max[Q^2,(1000/b)^2]} . $$

For $z\le1$, the alternating expansion gives $D\ge z^2(1/18-1/600)$. For 1 to 4 integrate this small-argument bound on the first 1/z of the path to get $D\ge(1/18-1/600)/z$. Above 4, integration by parts gives $\mathrm{Si}(z)\le\pi/2+2/z$ and D exceeds .98 for z≥100. The second inequality uses $-\log(1-x)\ge x$ and the specified second moment. At the favorable fast speed the cap must reach at least .320 or .234 GeV to preserve visibility with the respective whole-body k. A 1 keV pulse can transfer at most 2 keV. Such a large cap would also resolve the assumed aggregate. A correlated sequence, detector postselection, or interference outside the phase-only approximation requires a separate model. The routine also prints the slightly larger saturated-loss estimate assuming D≈1, distinct from this bound.

## Gravity and energetic cost

For isotropic free radiation the incident scalar flux is cu/E with u now denoting energy density. This is neither a directed net flux nor the one-sided flux through a plane. The scattering area multiplying this scalar flux is the same for all directions. Under the supplied Einstein equation with zero background subtraction, traceless radiation gives local orthonormal $R_{00}=8\pi G u/c^4$, again excluding supports. At 1 keV the A pulse needs u≈7.58×10⁶ J/m³ and cu≈2.27×10¹⁵ W/m². The equivalent incident energy through the specified aperture during the slow flight is about 3.72×10⁷ J. Changing σ₀ to ten times its value and reducing density tenfold preserves the rate and means. Finite-binomial exponents differ below the rounding sensitivity. It changes the radiation focusing by a factor ten, a contrast of 1.42×10⁻³⁶ m⁻². A vacuum with no incident quanta gives neither recoil nor this source. The missing energy goes into the cluster exactly per event. The radiating apparatus, walls, finite pulse gradients and escaping beam stress would all have to be included to predict an actual metric field. A finite pulse selects a frame and can exert drag. Stationarity, repeated reset and a Lorentz-invariant vacuum are not recovered.

A further state check uses one freely propagating boson polarization in an illustrative 1% energy band. In natural units the typical occupation is $2\pi^2 u/(.01 E^4)$. For length A this is about 72 at 100 eV but .00072 at 1 keV. Large occupations undermine independent particle scattering without a specified many-body state and stimulated rates. Thus the low-energy entries are formal channel tests only. The keV example can be dilute but has approximately four scatterings per million transits. It cannot realize a universal continuous diffusion law in the laboratory. No source with the postulated coupling has been detected.

### Could gravity alone supply the same kicks?

[Additional protocol](bath-gravity-plan.md). In natural units use the weak-field [gravitational Rutherford cross section](https://arxiv.org/abs/2107.10179) for a massless scalar incident on a heavy point mass. In a weak static metric $g_{00}=-(1+2\Phi)$, $g_{ij}=(1-2\Phi)\delta_{ij}$, the massless wave equation to first order gives $(\nabla^2+E^2)\psi=4E^2\Phi\psi$. Inserting $\Phi=-Gm/r$ into the Born amplitude gives $4GmE^2/q^2$, with $q=2E\sin(\theta/2)$. Therefore

$$
 \frac{d\sigma}{d\Omega}=\frac{(Gm)^2}{\sin^4(\theta/2)},\quad
 \sigma_{tr}=16\pi(Gm)^2\mathcal L,\qquad
 k=\frac{u E\sigma_{tr}}{3},\qquad
 R_{00}D^2=\frac{3 kD^2}{2G m^2 E\mathcal L}.
$$

Here $\mathcal L=\log(1/\sin(\theta_{min}/2))$, and the transport integral weights the angular kernel by $1-\cos\theta$. The cutoff $\sin(\theta_{min}/2)=\hbar c/(2ED)$ represents a finite 1 m range. The extreme alternative log 100 deliberately favors gravity. The weak-field criterion is $R_{00}D^2<.01$. Even the most favorable tested case requires **2.09×10²⁵**, so the same radiation cannot both produce the required variance by perturbative gravitational Rutherford scattering and inhabit the assumed weakly curved region. This number signals failure of the assumed approximation. It is not an estimate of curvature after a self-consistent nonlinear evolution. The result does not apply to collective metric fluctuations or an unspecified strong interaction.

## Replay

With NumPy and SciPy on one thread run

~~~bash
python -B bath.py >bath.log
python -B bath_gravity.py >bath_gravity.log
~~~

The second command consumes [bath.dat](bath.dat). Columns are length index 0=A or 1=B, E in eV, speed, model (0 independent phases, 1 coherent phases, 2 sphere, 3 whole), k in GeV³, expected scatters, log attenuation, Gaussian exponent, expected exciting scatters, recoil eV, excitation eV, incident trials (rounded for storage), J/m³, Ricci in m⁻² and scattering probability per trial. The first output conversion needed an explicit floating-point cast for the enormous integer trial counts. The finite probability was computed before that conversion. The maximum angular refinement difference uses 38% of the declared tolerance. The logarithmic-angle transport integral is independently checked numerically.
