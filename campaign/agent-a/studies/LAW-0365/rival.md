# Resolution limit for a null ray in a nonuniform volume field

[Pre-evaluation challenge](rivalplan.md) · [Exact polynomial checks](rival.py) · [Results](rival.log) · [Earlier homogeneous kernel](../LAW-0363/null.md)

**Scope.** This independent challenge received the conditional thinning hypothesis and previous optical assumptions. It used no primary simulator or primary scores. I read the full primary protocol after the calculations to check the scope. The challenge extends beyond the three smooth homogeneous hosts. Its target is the limiting direct coefficient **before** thinning, hence the reciprocal correction required by a multiplicative reader. The same impossibility applies to the reciprocal under relative loss. It does not exclude a fixed-aperture experiment, a procedure changing the target, or success on the specified homogeneous hosts.

## A pulse on the ray with no advance warning

Use coordinates $(t,x,y,z)$ on a 3+1 conformally Minkowski patch with volume factor $b=\Omega^4$. Insert a launch O at (0,0,0,0) and a receiver P at (1,1,0,0). Allow all endpoint-tube records in $x\le1/4$ and $x\ge3/4$, including proper clocks there, and even give the receiver the complete Poisson process in its causal past with exact coordinate marks and independent random tags. Aggregate calibration and signal channels have intensity $D b$ per coordinate four-volume in dimensionless unit-span coordinates. Extra copies with independent marks count toward D. Count-derived selections and recorded causal order are functions of this grant. Additional matter sensors reporting local metric data between tubes are extra resources. Signal endpoints are inserted, with no privileged readout of a continuum field value.

The beta weight in [0363](../LAW-0363/null.md) extends to spatial dependence by the same boosted diamond: in the null limit the longitudinal position and time both tend to u on the ray, and the transverse coordinates collapse. Bounded continuity thus gives, at unit endpoint scales,

$$
 H(b)=W^{-1/2},\qquad W=\int_0^1 6u(1-u)b(u,u,0,0)\,du .
$$

This is the limiting massless link coefficient. The conformally coupled continuum retarded solution at these endpoints is unchanged. The desired correction to the bare mean can therefore differ between the two hosts. The pulse used here changes the volume along the ray without bending the conformal null trajectory. No Einstein equation or matter energy condition is assumed for these prescribed backgrounds.

Take $f(v)=[4v(1-v)]^4$ for $0<v<1$, zero otherwise, $g(v)=(1-v^2)_+^4$, and compare $b_0=1$ with the positive $C^3$ field

$$
 b_1=1+\alpha f((x-1/4)/L)g((t-x)/\delta),\quad L\le1/2,\quad 0<\alpha\le1.
$$

The two endpoint tubes are identical, including the proper times and ideal prompt radar returns there. For $\delta<1/4$ the change starts after launch. At every point in the pulse, $t+|1-x|\ge1-\delta$. Even records sent by light from any changed event cannot affect a receiver deadline earlier than $1-\delta$. Thus a fixed positive safety margin can make all available laws exactly equal. The integrated change on the null ray remains $W-1=\alpha B_L$ independent of pulse width. Rational integration gives $B_{1/2}=344/1155$ and $B_{1/4}=164/1155$.

At receipt itself, couple the observations by adding independent Poisson points to the first host. For $v=x-t\in[0,\delta]$ the disk in the past of P has squared radius $2(1-x)v+v^2$. There is no affected disk for $v<0$. Hence, writing $f_L=f((x-1/4)/L)$,

$$
 \operatorname{TV}\le 1-e^{-\Lambda}\le\Lambda,
 \quad \Lambda=D\alpha\pi\int f_L(x)\int_0^\delta g(v/\delta)[2(1-x)v+v^2]dv\,dx .
$$

On the no-extra-point event, all causal pilot decisions agree under common random tags. Neither postprocessing nor using the entire available prefix improves the total variation bound. Because $H_0/H_1>101/99$ in the table, the 1% success sets are disjoint. Under any randomized estimator with the same inputs, the **smaller** of the two success probabilities over all preparations is bounded by $(1+\operatorname{TV})/2$. An unresolved or missing estimate counts as failure.

|$D=10^{12}$, $\alpha=1$, $\delta=10^{-7}$|$H_1$|Added count upper bound|Worst-host 1% success ceiling|
|---|---:|---:|---:|
|$L=1/2$|.87778908|.00063855|.500320|
|$L=1/4$|.93576887|.00039910|.500200|

[Code](rival.py) uses $22/7$ as an upper bound on π. These are analytic bounds. **The large shift concerns a limit.** At fixed total dose the finite observed empty-interval probability can barely change. Replacing the limiting H by an actual finite-dose count probability would remove this argument for a large discrepancy. At any fixed nonzero pulse width the extra count grows with D.

An ideal local determination of $b$ at the midpoint at crossing would separate the first pair. Its result travels along the same ray and allows no processing delay at the receiver. The second pair also matches this midpoint probe. A pulse can similarly fit a gap in a finite list of point probes, with a shrinking integrated difference. Phase clocks and energetic backreaction that constrain the allowed gradients can invalidate this class of rivals.

## Exploratory sharpening with a fixed smoothness budget

A precise rate can be given in the generous coordinate-tagged experiment. Fix a derivative order $p\in\{1,2,3\}$, require $1/2\le b\le2$, all partial derivatives through order p uniformly bounded by fixed positive constants, and $b=1$ outside the known interior slab $1/4<x<3/4$. Permit ideal causal delivery without fixed dead time. Then the minimax root mean square error of estimating H over these histories has order

$$
 D^{-p/(2p+3)}.
$$

**Lower bound.** In the first pulse multiply just the excess $b_1-1$ by $(1-(y^2+z^2)/\delta^2)_+^4$. Take $\alpha=c\delta^p$ with fixed $0<c\le1$ small enough for the specified derivative bounds and $\delta=D^{-1/(2p+3)}$. The null shift of H has order $\delta^p$. The affinity between Poisson laws is $\exp[-D\int(\sqrt{b_1}-1)^2/2]$, obtained by summing the geometric mean of the two configuration densities over event numbers on the changed region. By Cauchy–Schwarz applied to the difference of square roots times their sum, TV squared is at most one minus squared affinity. Use $(\sqrt{1+x}-1)^2\le x^2/4$ and integrate even the entire transverse pulse disk on the $v\ge0$ side. Its squared profile has area $\pi\delta^2/9$. Therefore

$$
 \operatorname{TV}^2\le D\alpha^2\delta^3\frac{\pi L}{36}
 \int_0^1 f^2\int_0^1 g^2 < .003917.
$$

Thus some host has probability bounded away from zero of absolute error at least half the separation. This gives the lower RMS rate. The slab-only estimates in the log are weaker checks without transverse localization.

**Upper bound.** Keep x in the known slab. At each mark put $s=(x-t)/\delta\in[1,2]$, $u=y/\delta$ and $v=z/\delta$ in $[-1/2,1/2]$, retaining only marks with all three coordinates in range. Every such mark can send its record by $1-\delta/2$ for sufficiently small δ, since $y^2+z^2\le\delta^2/2$ and $1-x\ge1/4$. This uses signals with speed one in the conformal chart.

Estimate the unknown part of W by the sum of $6x(1-x)K_t(s)K_x(u)K_x(v)/(D\delta^3)$ over these marks. Add the known outside integral. On each interval use a centered coordinate $q$ equal to $s-3/2$, u or v. For p=1 take both kernels equal to one. For p=2 subtract $18q$ from the time kernel only. For p=3 additionally add $390(q^2-1/12)$ to the time kernel and subtract $15(q^2-1/12)$ from each transverse kernel. Their integrals are one and their moments of degrees 1 through p−1 about the **target zero** vanish. [Exact checks](rival.log) give product squared norms 1, 28 and $70713/16$.

Taylor expansion in the three displaced coordinates bounds the bias by a constant times $\delta^p$. Independent Poisson increments give variance at most a constant times $1/(D\delta^3)$ by integrating the squared weights. Balance these terms as above and clip W to $[1/2,2]$ before applying the Lipschitz inverse square root. This proves the matching upper rate. The large high-order norm warns against a finite-dose precision claim from the exponent alone. The estimator uses signed arithmetic, a known coordinate intensity standard and precise optical tags. It does not implement local positive retention or establish a rate for bare unlabeled orders.

## Independent clock and distance challenges

Remove spatial inhomogeneity and instead permit an unknown time-dependent physical recording intensity. Put $a=1+\sigma_j f(4t-j)/4$ in quarter j of $[0,1]$ with signs from the table and $a=1$ elsewhere. Give every stream physical density proportional to $a^{-4}$. This supplies a compensating function of time. All coordinate intensities and causal order records now coincide exactly with the flat control. Supply equal conformal return ticks and a prompt radar bounce returning at $t=1/2$. Hold all optical coordinates fixed. Allow a phase calibration at the start. The proper time of each quarter is $(1+\sigma_j k)/4$ with $k=32/315$.

|Quarter signs|Total proper duration T|Radar length / T|First-quarter proper time|
|---|---:|---:|---:|
|Flat|1|1/4|1/4|
|++++|347/315|1/4|347/1260|
|++−−|1|347/1260|347/1260|
|+−+−|1|1/4|347/1260|

Thus a total phase reading with a stable independent clock defeats the first pair. The second pair survives this measurement and changes the radar fraction by over 10%. Measuring the half-return phase defeats it. The third pair survives both readings and changes a quarter duration by over 10%. The same count law gives disjoint 1% targets whenever these readings differ. A genuinely constant physical density or a separately calibrated continuous oscillator removes this particular freedom. A frequency drifting inversely with a restores it. The actual observed link law is unchanged under this compensation. A fundamental metric with the same records remains allowed.
