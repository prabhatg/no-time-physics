# A link from moving gravity to the spin dependence of a loop

[Original forecast](protocol.md) · [Dirac and Maxwell](spin.md) · [Independent calculation and extension to a metric](loop.md) · [Numerical cut](cut.log)

## Which quantity could be universal?

Use c=ℏ=1, signature +−−−, one preferred inertial frame, three spatial dimensions, and minimal Hilbert stresses. Take the low energy foliation theory of [Blas and Sanctuary](https://arxiv.org/abs/1105.5149) in the [0371 convention](../LAW-0371/foliation.md) with β=0, λ=a/(1−2a), 0<a<1/2. Both poles travel at the matter speed. Dust fixes one $G_N$. In the source quadratic action strip $4\pi G_N$ and the common massless propagator. Write $T=(r,j,U)$ for energy, momentum and stress, $s=\mathrm{tr}\,U$, and
$$
 X=U:U-s^2/2-2j^2+rs+r^2/2 .
$$
This is the Einstein contraction. The remaining numerator is $(1-a/2)X+a(r+s)^2/4$. Indeed dust gives 1/2 and the cross term between two masses gives the Newton potential. Eliminating a canonical scalar coupled to $B=r+s=2T^{00}-T^\mu{}_\mu$ contributes $g^2B^2/2$ in the same convention. Hence $g^2=2\pi G_Na$. Reversing the sign of the field leaves this result unchanged. This equivalence initially holds between conserved sources. It does not define a nonlinear quantum theory.

Define $\Delta_4$ as the Dirac minus transverse photon coefficient of the additive inverse squared-energy UV pole $E^4/\epsilon$ with $d=4-2\epsilon$, or equivalently the coefficient multiplying $E^4\log(\mu^2/(-p^2))$ in the massless bubble after subtraction. Use the spin-averaged projection of [spin.md](spin.md), first separating UV from IR and then evaluating the polynomial on the free shell. The sign reverses for a perturbation to the squared energy at fixed momentum. At leading gravitational order with ordinary gauge interactions switched off inside this loop, the result is
$$
 \boxed{\displaystyle
 \Delta_4=\frac{G_N}{24\pi}
 \underbrace{a}_{-\,\alpha_1/4}
 =\frac{G_N}{48\pi}\left(1-\frac{G_{\rm cosm}}{G_N}\right)
 =\frac{G_N}{10\pi}\left(1-\frac{P_{\rm quad}}{P_{\rm GR}}\right).}
$$
Here α₁ is the weak pair coefficient, $G_{\rm cosm}$ assumes constant couplings on the homogeneous solution, and power uses the prescribed traceless source of [0371](../LAW-0371/transfer.md). This relates one loop subtraction to tree parameters at the same order. It is conditional on common cones, one universal vertex and no additional light interactions at this order. It predicts neither a measured speed nor an orbital decay rate. Measuring two values of a formal subtraction scale is impossible. A true observational comparison requires a finite inclusive response in calibrated material units. At $a=10^{-5}$ even the dimensionless size $\Delta_4 E^2$ at 1 PeV is only about $9\times10^{-34}$ per log for a nonreduced Planck mass of $1.22\times10^{19}$ GeV.

## Why the spin difference survives

For a massless homogeneous bubble use a polynomial numerator and separate the UV term before the on-shell limit. Shift internal matter momentum to $k=xp+l$. Terms with contracted pairs of l carry a power of $-x(1-x)p^2$ in the logarithmic coefficient. At $p^2=0$ the quartic residue thus samples the collinear vertex. Equivalently take the limit of the timelike two-particle cut normalized to unit phase space. For $0<x<1$ the internal matter momentum approaches xp. Minimal scalar and transverse electromagnetic stress on that line are null dyads, with energy entry $2xE^2$ for like polarization. Spinor stress has the same tensor direction between collinear spinors, with spin-averaged squared energy entry $x(1+x)^2 E^4$. The factor $B=2r$ on these states doubles every vertex. The squared weights after dividing by $E^4$ are therefore
$$
 f_D=4x(1+x)^2,\qquad f_\gamma=f_{\rm scalar}=16x^2,\qquad
 f_D-f_\gamma=4x(1-x)^2 .
$$
Integrating over x gives 17/3 versus 16/3, difference 1/3. Multiply by $g^2/(16\pi^2)$. The positive difference on every open subinterval rules out cancellation by an incoherent sum of positive copies with the same vertex. A shift of one local quartic coefficient can remove a relative offset at one scale. It cannot zero this running on an interval. Improvements change the scalar comparison, see [loop.md](loop.md). The massive Dirac projection also has lower-order terms, including a mass-dependent kinetic logarithm. The proof does not constrain arbitrary nonminimal interactions.

## Extension beyond the scalar square

This extension followed the main calculation. For the [0370 constant single luminal pole](../LAW-0370/pole.md) the same numerator can be reorganized as
$$
 Q=E_T X+g_0 r^2+2h r(s-r)+m(s-r)^2+V(j^2-r^2),
$$
$$
 E_T=\gamma^2-2m,\quad h=(\gamma-E_T)/2+m,\quad V=2(E_T-\mathcal D),\quad
 g_0=(1+\gamma)^2/2-2\mathcal D
 =(\gamma-1)+(\gamma-1)^2/2-\alpha_1/4 .
$$
Here m is a static pressure coefficient, $\mathcal D$ the drag ratio. The last equality uses [weak translating pairs](../LAW-0371/boost.md). Expanding gives coefficients 1/2, γ, $m-E_T/2$, $-2\mathcal D$, $E_T$ for $r^2,rs,s^2,j^2,U:U$. On a null dyad only $g_0 r^2$ survives. Positive radiation on all conserved stresses requires $g_0\ge0$. Thus in this class $\Delta_4=G_Ng_0/(24\pi)$. With γ=1 and the proper gate $g_0=a$. The forward gate instead has $g_0\simeq0.00149558$. This statement assumes an admissible vacuum continuation. It supplies no such completion for the old timing algorithm.

The argument uses local minimal vertices and a homogeneous degree −2 kernel with integrable Euclidean angular factors. For gauge-dependent longitudinal differences the divergence cancels the internal matter inverse after projection. The remaining tadpoles have no UV logarithm by radial power counting, as detailed in [the Ward argument](loop.md). Extra poles, nonintegrable constraints, new higher-derivative vertices, a different state or independent matter terms require a fresh calculation. The stable linear metric response on conserved probes is insufficient to rule out all these possibilities.

## Check away from the free shell

[cut.py](cut.py) uses $p=E(1,0,0,b)$, $b=\sqrt{1-\rho}$ and $k/E=(x,\sqrt{\rho(1-c^2)}\cos\phi/2,\sqrt{\rho(1-c^2)}\sin\phi/2,(b+c)/2)$ with $x=(1+bc)/2$. Average uniformly over rest polar cosine c and azimuth. Explicit gamma matrices and two physical internal photon polarizations check the integrands. For example the reduced fermion gives $(1+x)^2(4x-\rho)$. Keeping both inverse legs adds $2(1+x)x\rho+\rho^2/4$. The first off-shell check failed because the last term in the comparison was initially written with factor 1/2 where the trace gives 1/4. The executable uses the corrected trace. The collinear forecast is unchanged.

|ρ|Full Dirac|Reduced Dirac|Photon, either|Scalar|Full minus photon|
|---|---:|---:|---:|---:|---:|
|1/16|5.552734|5.448242|5.002604|5.250000|.550130|
|1/256|5.659508|5.652996|5.312510|5.328125|.346998|
|1/4096|5.666219|5.665812|5.332031|5.333008|.334188|

All four bin differences are positive at every virtuality. The paired 32-node E=1 and 64-node E=2 rules agree within $10^{-9}$ with eight azimuths. Null coupling gives zero. The off-shell differences depend on which field is excited. This discontinuity concerns a timelike source with prescribed normalization. It gives no free on-shell decay probability. The null bubble alone in dimensional regularization is scaleless. Its zero would mix infrared and ultraviolet poles.
