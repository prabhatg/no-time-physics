# What do null echoes, bulk counts and a cone flux determine?

[Forecast and follow-up](records-plan.md) · [Evaluator](records.py) · [Trials](records.dat) · [Results](records.log)

**A clock and ruler can share one calibration and fail separately.** Even a calibrated null response leaves smooth geometries with exactly the same tested records. The stronger construction below uses one extra harmonic. These are alternatives for the specified measurements. A complete set of bulk causal comparisons or a different set of pulses can distinguish more.

## An unsynchronized instrument

Two comoving rails A and B at fixed unknown comoving separation d exchange one marked pulse, reflected immediately on every arrival. At A, three consecutive round trips bound three disjoint open causal diamonds. Count unmarked bulk events in each by causal comparison. Supply their constant physical Poisson four-density ρ. The reader receives the ordered three counts and echo identities. There are no clock ticks, affine parameters, synchronized pulse labels, axes or externally supplied value of d. Instantaneous reflection, comoving preparation, lossless recording, a known background family and complete collection are assumptions. The tagged rail events do not enter the counts. The null rays are additional records, since two independent bulk Poisson events almost surely have nonzero interval.

The evaluator uses a spatially flat FLRW metric in conformal time, $ds^2=a^2(-d\\eta^2+d\\mathbf r^2)$. Write $x=\\eta/d$ with the middle reflection at B at x=0. Null incidence puts the four returns or departures at A at −3, −1, 1, 3. Let $a(xd)=a_* W(x)^{1/4}$ and $h=a_* d$. The central proper duration D on A and source-slice separation L in the B-reflection slice are
$$
D=h\\int_{-1}^1 W(x)^{1/4}dx,\\qquad L=hW(0)^{1/4}.
$$
L is the intrinsic length on the specified homogeneous slice. Identifying that slice assumes the comoving congruence. The diamond centered at $k=-2,0,2$ has spatial coordinate radius $d(1-|x-k|)$. Its count mean is
$$
\\mu_k=\\frac{2\\pi}3\\rho h^4 V_k,\\qquad V_k=2\\int_{-1}^1 (1-|u|)^3 W(k+u)du.
$$
Disjointness gives independent counts. For $W=\\exp(bx)$, $V_k=e^{bk}K(b)$ and
$$
K(b)=24\\frac{\\cosh b-1-b^2/2}{b^4},\\quad K(0)=1.
$$
Thus $b=\\log(\\mu_2/\\mu_{-2})/4$, $L=[3\\mu_0/(2\\pi\\rho K(b))]^{1/4}$, and $D=2L\\,\\sinh(b/4)/(b/4)$ by continuity at zero. The reader uses raw central count and half-corrected outer counts. It evaluates K by its positive series. The generator independently integrates the spatial volume with 384 Gauss nodes and checks against 192. The test sets h=1 in evaluator units and supplies only ρ, varied to change the flat reference mean. Unknown ρ leaves a common absolute-scale ambiguity. Even the target time is geodesic proper time conditional on metric motion of a test body. A massive internal oscillator or a matter-based clock rate has yet to be derived.

## A test that separates the two failures

Choose two period-one W functions,
$$
W_T=1+.97\\sin(2\\pi x),\\qquad W_L=1+.4[\\cos(4\\pi x)-3/(4\\pi^2)].
$$
Both have exactly the same count means as flat for every integer-centered unit-halfwidth diamond. For the sine use oddness. For the cosine integrate twice by parts to obtain $4\\int_0^1(1-u)^3\\cos(2\\pi n u)du=3/(\\pi^2n^2)$. This matches the full law for any consecutive sequence on A. Rail null incidence alone is unchanged by the conformal factor. Thus no amount of repetition of these readings identifies an arbitrary expansion history.

|Profile|Proper time D|Length L|Duration RMS|Length RMS|Static length RMS|
|---|---:|---:|---:|---:|---:|
|Flat|2|1|.551%|.551%|.551%|
|b=1|2.02090|1|.556%|.552%|.985%|
|b=−1|2.02090|1|.569%|.570%|.997%|
|b=2|2.08438|1|.535%|.562%|3.40%|
|b=−2|2.08438|1|.562%|.569%|3.46%|
|b=3|2.19284|1|.493%|.687%|7.86%|
|Time rival|1.85093|1|8.04%|.537%|.537%|
|Length rival|1.96791|1.08180|1.67%|7.62%|7.62%|

Entries use 256 independent trials per row, reference mean 2048. The static reader always uses b=0. In the last two rows exactly one output per row fails the 5% target in **every** trial. The lower-density test includes 156 of 256 trials with an empty diamond at b=3. The log gives approximate 95% delta-method RMS half-widths, 95th absolute percentiles and numbers of failures. No empty trial was excluded.

## Can a direct-cone reading break the degeneracy?

Add a second sampling apparatus. Use the massless **conformally coupled** retarded kernel $\\delta(\\Delta\\eta-r)/[4\\pi r a_{\\rm rec}a_{\\rm src}]$, obtained by solving the flat equation for the field multiplied by a. The source carries the physical volume factor $a_{\\rm src}^4$. At the return at x=1, gate direct predecessors by causal reach from the initiation at x=−1. On the receiver cone this selects $0\\le x\\le1$. Radial integration against a constant source gives $h^2 F/2$ where
$$
F=2W(1)^{-1/4}\\int_0^1 (1-x) W(x)^{3/4}dx.
$$
Use independent Poisson marks proportional to this measure with known intensity $\\lambda=4096$ per evaluator area. In the flat-null test read $2N_{\\rm cone}/\\lambda$ divided by $[3(N_0+.5)/(2\\pi\\rho)]^{1/2}$. This requires absolute registration efficiency and calibrated flux. An unknown profile-dependent efficiency can rescale the means. A solver with a prescribed fixed sample count would instead have to report its normalization. A continuous impulse weight does not by itself imply this particular noise process.

The exact-integral predictions evaluated numerically are F=1, 1.18590, .89579. Observed means are .99828 ± .00147, 1.18999 ± .00174 and .89747 ± .00143, respectively. The two differences are 84.37 and −49.26 combined empirical standard errors under the synthetic protocol. Both pass the registered discriminator.

## Stronger rival after scoring

Include a second harmonic,
$$
W=1+A[\\cos(2\\pi x)-3/\\pi^2]+B[\\cos(4\\pi x)-3/(4\\pi^2)].
$$
The same volume proof applies. Evenness and periodicity give F=1 exactly when $g=\\int_0^1 W^{3/4}dx-W(0)^{1/4}=0$. Reversing the pulse direction in conformal time gives the same integral. The following brackets have positive g at the lower B endpoint and negative at the upper. Continuity proves an exact root in each.

|A|B bracket|L range|Approximate D|
|---:|---:|---:|---:|
|−.5|.6204 to .6205|1.05209 to 1.05212|2.0008|
|.3|−.4684 to −.4682|.93856 to .93863|1.9256|

For certification, expand $\\cos(4\\pi x)=2c^2-1$ with $c=\\cos(2\\pi x)$. By evaluating the quadratic minimum on [−1,1], $W>.15$ throughout both brackets. Direct differentiation gives $|W'|<12$, $|W''|<150$. The second derivative of either fourth-root or three-quarter power is bounded by $36(.15)^{-7/4}+150(.15)^{-3/4}<1800$. Thus the composite midpoint integral error is below .000005 at 4096 cells. The script combines this with Arb ball arithmetic at both endpoints. L increases with B, and the quoted approximate durations use the endpoint integrals with possible interior change bounded by $2(.25)(.15)^{-3/4}(1.08)\\Delta B<.00046$.

For the second bracket a flat length estimate errs by over 6.5% even at infinite precision. Neither bracket forces a 5% time error. These rivals preserve the complete tested incidence and count law including the added aggregate flux under independent sampling. They need not preserve the distribution of resolved predecessor locations or other source profiles. A delayed pulse gated to a noninteger subdivision would add information and require a way to define the gate. All tests admit a fundamental metric generating the same record statistics.

Run **python -B records.py > records.log**. Rows in records.dat are case index in table order starting at zero, flat mean, trial, three undirected bulk event totals in chronological order and direct null count (−1 if unavailable). The script requires NumPy, SciPy and python-flint.
