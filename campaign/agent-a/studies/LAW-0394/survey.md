# Does the saturated future horizon survive DESI DR2?

**Yes, conditional on the matter prior.** The frozen fixed-density test favors constant Λ by 55.1 to 1. Giving the models the same broader matter-density prior yields odds within 2% of unity. The change survives two separate implementations and the full data check. No evidence here selects a boundary origin.

## Before fitting

[Public protocol](https://github.com/prabhatg/no-time-physics/commit/311bff7fdf3a008f4f2f4ccb8d87e58af8984afb) · [DESI DR2](https://arxiv.org/abs/2503.14738) · [Gaussian release](https://github.com/CobayaSampler/bao_data/tree/master/desi_bao_dr2) · [Earlier contrasts](../LAW-0384/README.md) · [Related joint ACT and DESI analysis](https://doi.org/10.1088/1674-1137/ae3be2)

The [Cohen–Kaplan–Nelson](https://arxiv.org/abs/hep-th/9803132) UV/IR argument motivates limiting the energy in a region. Under the additional flat-ball convention $4\pi L^3\rho/3\le L/(2G)$ one gets $\rho\le3M^2/L^2$. This uses a Schwarzschild energy comparison and applies it to the dark sector alone. It is no collapse theorem for an expanding universe. Set $\rho_d=3c^2M^2/L^2$. The ratio to the ceiling is $c^2$ at **every** bond count. Filling any positive fraction is compatible with the same area coefficient. Setting c=1 needs saturation. The free prior includes c>1 as a phenomenological stress test outside that literal bound.

Use [Li's horizon](https://arxiv.org/abs/hep-th/0403127) $L=a\int_t^{t_f}dt'/a(t')$, a supplied future boundary. For c below one allow the finite future singular endpoint. With flat GR, dust, a separately conserved dark component, negligible late radiation and $\Omega=\rho_d/(3M^2H^2)$,

$$HL=c/\sqrt{\Omega},\quad \dot L=HL-1,\quad w=-\frac13-\frac{2\sqrt{\Omega}}{3c}.$$

Writing $x=\log(1+z)$, the background equations are

$$\frac{d\,{\rm logit}\,\Omega}{dx}=-1-2\sqrt{\Omega}/c,\quad E^2=\Omega_{m0}e^{3x}/(1-\Omega),\quad \chi'=e^x/E.$$

Start with $\Omega(0)=1-\Omega_{m0}$, $\chi(0)=0$. Continuing to the future gives $\Omega\to1$, $1-\Omega\propto a^{-1-2/c}$, so $L/a\propto a^{-1/c}\to0$, satisfying the lost integral boundary condition. Proper time to infinite a is finite when c<1. This global input is absent from the static code. At fixed .315, saturation predicts w at z=0, .510, 2.33 of −.88510, −.77428, −.58007. With a Hubble radius instead of the event horizon the fractional density is constant, forcing dust-like behavior for conserved dust and a nonzero residual dust fraction. Thus saturation alone supplies no accelerated history.

## What was scored

[Means](desi_mean.txt) and [covariance](desi_cov.txt) are byte-checked in [contrast.py](contrast.py). The 13 predictions are K times $\chi$, $1/E$ or $(z\chi^2/E)^{1/3}$ according to the release labels. $K=c_{\rm light}/(H_0r_d)$ is uniform on [22,38]. No CMB or supernova likelihood. These public data were used before. No new observation or out-of-sample forecast is implied.

For each anisotropic pair write $X=\log(1+z)$, $Y=(1+z)D_H/r_d$, $M_i=D_{M,i}/r_d$. Take six $X_iY_i-M_i$ and both $(X_j-X_i)Y_j-(M_j-M_i)$ and $(M_j-M_i)-(X_j-X_i)Y_i$ for all 15 redshift pairs. The 36 rows H are redundant. With $C=LL^T$ use the right singular vectors spanning the rows of HL times $L^{-1}$ as P, rank **11**. This retains full induced covariance, removes the isotropic datum and one coasting direction. The second score uses all 13 with $P=L^{-1}$. They overlap and cannot be multiplied.

Let $y=P\,{\rm data}$, $r=P\,{\rm model}(K=1)$, $d=\|r\|$, $\hat K=y\cdot r/d^2$. The common Gaussian normalization cancels within each rank. Integrating K exactly gives

$$Z=\frac{\sqrt{2\pi}}{16d}\exp[-\|y-\hat Kr\|^2/2]\{\Phi[d(38-\hat K)]-\Phi[d(22-\hat K)]\}.$$

Integrate with normalized uniform priors for the additional parameters. This charges the parameter volume. Neither a best-fit ratio nor a BIC penalty is added. With equal prior model weights the decision threshold is 10. Fixed-model residual probabilities use rank minus one degrees of freedom for an unbounded fitted scale, whose optimum lies inside the interval in these cases.

|Rank|History, Ωm=.315|K at optimum|χ²|Residual p|Evidence / Λ|
|---|---|---:|---:|---:|---:|
|11|ΛCDM|26.27060|10.61113|.38861|1|
|11|c=1|25.59682|18.58583|.04585|.0181441|
|11|c uniform [.4,1.6]|profile c=.72942|16.76311|—|.0112030|
|11|Unit stochastic, all histories / survivors|—|—|—|≤.001504 / .01480|
|13|ΛCDM|29.92074|14.15426|.29097|1|
|13|c=1|31.07448|31.92904|.001419|.000143455|
|13|c uniform [.4,1.6]|profile c=.90744|31.26987|—|.000044828|
|13|Unit stochastic, all histories / survivors|—|—|—|≤.004371 / .04302|

The stochastic rows reuse the [LAW-0390 prescription](../LAW-0390/cosmos.md) and [LAW-0391 replay](../LAW-0391/volume.log), including the different dust-cone start at a=.25, fixed unit amplitude, no additive Λ and 32 steps. These are individual 95% Monte Carlo upper limits, rounded out, for a discretized comparator. Of 1,048,576 histories 106,538 survive. Failures have zero likelihood in the primary comparison. Rank-11 effective sample size 1.54 makes the point odds unreliable. No prior over amplitude was added. [LAW-0167](../LAW-0167/README.md), [0185](../LAW-0185/README.md), [0389](../LAW-0389/README.md) and [0390](../LAW-0390/README.md) motivate keeping the counting, stochastic prescription and density normalization separate.

|Rank and Ωm prior|c=1|Free c|c uniform [1,1.6]|c uniform [.4,1], diagnostic|
|---|---:|---:|---:|---:|
|11 fixed|.01814|.01120|.00443|.01797|
|11 uniform [.2,.4]|1.01640|.58516|.76016|.41016|
|13 fixed|.00014346|.00004483|.00002349|.00006616|
|13 uniform [.2,.4]|1.02153|.36321|.31292|.41351|

All entries relative to Λ with the **same** matter prior and rank. The fixed-density prediction and free-c profile improvement both occurred. The nominal primary 5% rejection is fragile. The exploratory [profile](om394.log) crosses .05 at .31391 on the high side, gives .13812 at .300 and reaches χ²=9.481 near .26556. Λ prefers .29965. Their displacement .034 is an external matter-calibration target, not an independent error estimate. An ideal direct w measurement at z=.51 with error below .075 would resolve the fixed background from −1 at three standard deviations, ignoring reconstruction and nuisance covariance. No present w bin is claimed.

## Checks

[Main](survey.py) · [log](survey.log) · [independent](independent394.py) · [log](independent394.log) · [Arb](balls.py) · [log](balls.log)

The second calculation evolves the comoving horizon directly, $H_0L/a=c/\sqrt{1-\Omega_{m0}}+\chi$, projects out two null modes in precision space, and quadratures K independently. Splitting the c integral at one and doubling Gauss orders 32 to 64 gives the displayed precision, with the rank-13 marginalized ratio changing by about two millionths for saturation. This is a numerical convergence test.

For c=1 put $u=\sqrt{\Omega}$. Invert the strictly decreasing primitive $F=[8\log(1+2u)+\log(1-u)]/3-\log(1+u)-2\log u$ at $F(u_0)+x$ by 115 bracket steps. Then $\chi=e^{-x/2}\sqrt{(1-u^2)/\Omega_{m0}}/u-1/u_0$. Arb encloses both fixed histories, including validated analytic integration for Λ, released decimal covariance inversion, projection and truncated Gaussian evidence. The printed numbers are rounded centers with over 65 relative bits checked internally. Continuous prior quadrature, data Gaussianity and astrophysical assumptions have no such certificate.
