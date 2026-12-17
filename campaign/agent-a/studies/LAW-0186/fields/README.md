# LAW-0186 · Does a mobile charge measure the photon speed?

**The compensated signal moves. Its speed is unresolved.** For the nearest-neighbor comparator, 51 of 64 preselected finite-momentum ratios have a finite block error and **zero** have a two-error interval inside [0.99, 1.01]. Frozen flux, short time windows and a freely shiftable static energy all matter. A second test that cancels the static energy still fails to find stable speeds. These data establish neither distinct limiting cones nor one universal cone.

The design in [protocol.md](protocol.md) precedes scoring. Its local checksum is a consistency check only. The loop, constant-flux subtraction and static-energy tests are additional diagnostics. This is the positive nearest-neighbor control, separate from the improved action. No data from the two are pooled.

## Dynamics and the two measurements

The periodic box has three spatial axes of side L and Euclidean period T. At each oriented link use a unit complex U and one unit-charge complex field per site. In lattice units,

$$
S=2\sum_{p}(1-\Re U_p)+\sum_x 0.1^2|\phi_x|^2+
 .25\sum_{x,\mu}|\phi_x-U_{x\mu}\phi_{x+\mu}|^2.
$$

The sign of the nearest-neighbor transfer kernel follows by cutting a temporal layer in temporal gauge. Apart from positive slice factors, each spatial link gives a convolution with $e^{2\cos\theta}$ whose Fourier weights are positive by the double exponential series. Every temporal scalar edge gives a Gaussian convolution with positive Fourier transform. Products preserve positivity, as does projecting the kernel on both sides onto gauge-invariant states. This argument needs adjacent slices and the displayed action.

[joint.cpp](joint.cpp) alternates these two sweeps in lexicographic order.

* Even sweeps refresh each scalar from its exact conditional with mean $(h/d)\sum U\phi_{\rm nbr}$, using the conjugated link for a backward step, and complex noise of mean square $1/d$. Here $h=.25,d=8h+.01$. Each link then gets a symmetric Metropolis proposal with phase uniform in ±0.75, or ±π with probability .04. The local exponent is $\Re(U^*A)$, with A the six parallel staples times 2 **plus** $2h\phi_x\phi_{x+\mu}^*$. Removing this term would lose matter feedback.
* Odd sweeps reflect each scalar about its conditional mean and each link about the direction of A. These fixed-neighbor maps are involutions of unit absolute Jacobian and preserve the local weight. Very small A gives the identity. [checks.py](checks.py) checks the real polynomial identities by Z3. [Checks.lean](Checks.lean) checks phase cancellation, scalar reflection and the static shift identity on integer representatives. Neither system certifies stochastic equilibration.

Cold starts use U=1 and zero matter. Hot starts use independent uniform phases and Gaussian noise. Seeds are 186123000 + 1000L + 10T + hot. Save one configuration every four sweeps after 600 warm-up sweeps, beginning just after sweep zero. Each start contributes 384, 192, 128 and 128 records on (L,T)=(8,12),(12,12),(16,12),(12,20) respectively. These eight histories give 1,664 records with no flux selection. The real-space measurements share their histories exactly.

* **Photon.** Fourier transform the magnetic components $\sin F_{yz},\sin F_{zx},\sin F_{xy}$ at their plaquette centers, with normalization $1/\sqrt{L^3}$. Let $p=2\pi n/L$ and $q_i=2\sin(p_i/2)$. For ray 110, a is perpendicular to q in its occupied plane. For 123, use the plane of the components of absolute integer labels 1 and 2. Set $b=\hat q\times a$. Take real lag products with conjugation and average all time origins. Average the cubic star, pairing p and −p by conjugation, leaving 6 or 24 representatives. This measures two independent projections, with correlated errors. No assumption of an exactly transverse nonlinear sine operator is needed.
* **Charge.** Conditional on U the scalar two-point function is $G=H[U]^{-1}$. Solve one column at origin o by conjugate gradients. Verify the squared residual below $2\times10^{-20}$. Attach to $G_{xo}$ a directed Wilson line from o along time at the origin and then across space to x. At a spatial step back toward the anchor weight direction i by remaining distance on i divided by remaining total distance. Split antipodal choices equally. The recursion averages all shortest paths. Average both temporal signs and Fourier project the real part onto zero momentum and the same two cubic stars. Under site phases, the path transforms by $g_o g_x^*$ and the column by its inverse. The result is a neutral source-to-string cross correlator. Momentum labels the **relative displacement**, since the static charge can absorb momentum. There is no claim of a charged pole or positive weight for this cross correlator.
* **Checks.** On each first recorded configuration [charge.cpp](charge.cpp) applies an arbitrary site rephasing, solves again and requires agreement within $10^{-8}$. At U=1 every lag and mode must match $\cosh[(T/2-t)E]/[2h\sinh E\sinh(TE/2)]$ within $10^{-7}$, where $E=2\operatorname{asinh}(\sqrt{(.01+h_s q^2)/h}/2)$. Repeat the free test and the conditional measurements at $h_s=1.44h$ in space with h temporal. This changes a valence probe alone. Only $h_s=h$ has matching sea feedback. Equal axes enter the action by construction.

## Speed, uncertainty and mass

[score.txt](score.txt) reports independent adjacent estimates at centers 1, 2, 3. Parentheses contain **absolute** one-error estimates. Use $E(t)=\operatorname{acosh}[(C_{t-1}+C_{t+1})/(2C_t)]$ only for positive triples with argument above one. A single periodic pole would make this constant. The residual rows also give $(C_{t-1}+C_{t+1})/2-C_t\cosh E_{free}$ without imposing positivity. For the photon set the free mass to zero. Undefined estimates or resamples stay undefined. The charge motion statistic is $C_0(1)/C_0(0)-C_k(1)/C_k(0)$ with momenta as subscripts. Every 110 start gives a positive difference, from .08093 ± .00075 to .18039 ± .00176.

For each polarization evaluate $R=\sqrt{E_c(k)^2-E_c(0)^2}/E_\gamma(k)$. This is a finite-volume diagnostic. The free finite-momentum values run from .9968 to .9978. The four columns after an R row's block size, ray and center are Ra, Rb, the valence/base ratio of square-root charged gaps and $2(E_a-E_b)/(E_a+E_b)$. The nominal gate uses centers 2 and 3. No pooling across periods or starts.

| L,T | start | 110 Ra, center 2 | 110 Rb | 123 Ra | 123 Rb |
|---|---|---:|---:|---:|---:|
| 8,12 | cold | .940(.027) | .888(.033) | .895(.077) | .905(.056) |
| 8,12 | hot | .826(.031) | .781(.027) | unresolved | .792(.062) |
| 12,12 | cold | .949(.046) | .930(.055) | .976(unknown) | .933(.050) |
| 12,12 | hot | .847(.030) | .921(.037) | .930(.058) | .994(.055) |
| 16,12 | cold | 1.024(.053) | .988(.055) | .909(.032) | .936(.032) |
| 16,12 | hot | .531(.056) | .957(.071) | .894(.031) | .905(.041) |
| 12,20 | cold | .875(.034) | .840(.035) | .886(.047) | unresolved |
| 12,20 | hot | .926(.051) | .853(.018) | .922(.035) | .878(.064) |

On the largest cold spatial volume at center 2, 110 gives $E_a=.487(.024), E_b=.505(.028), E_c=.831(.008), E_c(0)=.665(.012)$. The compensated rest energy far exceeds the free .200. It includes source and interaction energies. The valence change multiplies the 110 gap speed by 1.163(.002). The 110 cold period change at L=12 gives −.075(.057) and −.090(.065) in R. A three-volume interpolation of the cold 110 Ra minus one at T=12, center 2, gives coefficients .173(.194), −.583(.608), .319(.371) against $1,|p|^2,|p|^4$. Three points leave no residual degree of freedom. Finite volume and lattice artifacts are confounded. The free nearest-neighbor polarization split is identically zero, so a factor of 16 is inapplicable here.

Use paired delete-block jackknives within each history, 16 records per block, with 8 and 32 as sensitivity tests. Each nonlinear quantity is recomputed from the retained correlator means. The estimates preserve within-stream correlations. Compare independent histories in quadrature. Each chain row gives the mean and error, lag-one correlation and integrated autocorrelation in saved-record units, then errors at block sizes 1, 8, 32 and the first-half minus second-half mean. Correlator chain rows use lag 1 in Euclidean time. For Monte Carlo autocorrelations sum adjacent positive pairs starting at lag 1 until the first nonpositive pair and add 1/2. On the largest cold spatial volume the plaquette, a110 and c110 estimates are 1.44, 1.09 and .61. Short series and frozen sectors can conceal much longer scales. These are conditional errors, without coverage guarantees or an equilibrium certification.

## A static line can fake a change of speed

Multiplying the compensator by $e^{-.1t}$ changes no sampled weight. On the largest cold spatial volume it moves center-2 110 Ra by **+.0642(.0033)** and Rb by **+.0620(.0035)**. Even for ideal forward levels, a constant line energy a adds $2a(E_k-E_0)$ to the squared gap. The rest subtraction does not eliminate this freedom.

[offset.py](offset.py) tests a remedy on both rays. Let x and y be the 110 and 123 charged log decrements $\log(C_t/C_{t+1})$ minus the corresponding rest decrement. The arbitrary constant cancels exactly, checked on all recorded means. Write p and q here for the respective **squared measured photon energies**. If $x(x+2M)=vp$ and $y(y+2M)=vq$ share a nonnegative mass M and positive squared speed ratio v, elimination gives $vD=N$, where $D=xq-yp$ and $N=xy(y-x)$. [offset.txt](offset.txt) gives D−N, √v and M for each polarization, enforcing 0 < x < y for the inverted estimates. The −1 start denotes synthetic free periodic correlators. Backward propagation biases the forward decrement. Even in this free control the largest spatial volume gives 1.071 at center 3. Its cold interacting a estimates are 1.43(.28), .704(.083), 1.26(unknown) across the three centers. The offset-independent estimate is unstable. A mobile-neutral total-momentum operator and longer periods are needed.

## Finite-scale gauge strength and flux

Take temporal Wilson rectangles averaged over origins and spatial axes. At r=2,3,4 compute the diagonal mixed forward difference of −log W from sides r−1 to r. Divide by the same difference of the periodic Gaussian unit-charge coefficient
$$
\frac1{2V}\sum_{k\ne0}
\frac{\hat k_i^2+\hat k_t^2}{\hat k^2}
\left|\sum_{a=0}^{R-1}e^{iak_i}\sum_{b=0}^{S-1}e^{ibk_t}\right|^2.
$$
This follows by summing the four oriented line currents and contracting with the inverse Laplacian. It calibrates an effective $e^2$ on the box. At L=16,T=12 cold it goes from .5847(.0019) to .607(.027) against bare .5. The hot values are .651(.001) to 1.732(.021). Hot magnetic defect density .000376 exceeds cold .0000097. The hot mean flux in several planes is far from an integer.

At L=8 hot, two temporal fluxes stay near +1 and −1. The nominal r=4 coupling is 10.08(.05). For diagnosis only, multiply each measured temporal plaquette by the inverse phase of a uniform flux equal to its plane's rounded volume-mean winding on that configuration. The coupling becomes .590(.039), close to cold .569(.033). This does not repair the defect-rich L=16 hot result. Flux stripping changes the observable only. No running sign, continuum charge or string tension is inferred.

## Replay and record layout

From this directory run `bash replay.sh /absolute/path/to/fields186` after extracting `LAW-0186-records.zip`. Alternatively run `bash replay.sh --full` for deterministic generation and all checks. The full run needs about 2.2 GB temporary disk, uses eight processes and cleans the binary gauge records on exit. The default searches nearby fields186 directories before falling back to generation. Tested with g++ 14.2 on x86-64, Lean 4.19 and the parent Python requirements. Exact random stream and binary checksums depend on compiler, standard library, architecture and math library. The fast route checks the text annex independently of compiler details.

Files use L-T-hot, 0 cold and 1 hot, one row per saved configuration. All lag blocks run from 0 through T/2 inclusive.

* `.obs` gives sweep, acceptance, mean real plaquette, mean scalar norm squared, mean real nearest hop, mean absolute cube winding, scalar action per site (the Gaussian identity predicts one), then six plane fluxes xy,xz,xt,yz,yt,zt. Flux is principal angle averaged over all plaquettes in that orientation times plane area divided by 2π. Rounded changes alone do not certify tunneling.
* `.magnet` has a110, b110, a123, b123. `.charge` has rest, 110, 123 for the matched operator and then for the valence change.
* `.loops` and `.strip` have 16 means each, temporal side varying fastest from 1 to 4. The latter is the uniform-phase diagnostic.

Spatial axes, Euclidean adjacency, boundary periods and equal bare coefficients are inputs. The duration and displacement labels count those supplied steps. Neither physical time nor distance is derived here. A fundamental metric with the same statistics remains allowed.
