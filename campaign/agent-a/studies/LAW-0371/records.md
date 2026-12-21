# Can two stationary clocks implement the cutoff before seeing the target?

[Forecast and extension](recordsplan.md) · [Independent decoder](records.py) · [Scores](records.log) · [Earlier count test](../LAW-0370/instrument.md)

**Yes for calibrated stationary links. The same records also implement competing endpoint means.** The reviewer received the optical metric, the geometric cutoff and the earlier count study. The original instrument cases were specified without new action coefficients. The η=−8 extension was requested after those cases ran. [Two-way time transfer](https://www.nist.gov/pml/time-and-frequency-division/time-distribution/two-way-satellite-time-and-frequency-transfer) and [circulation obstructing global synchronization](https://arxiv.org/abs/1009.3005) are established. This is a synthetic transfer test of what this particular clock rule costs.

## What Y knows

Let $X=N_x t+u$, $Y=N_y t+v$ be local proper readings with arbitrary origins in the same physical unit. The stationary optical metric is $N^2[-(dt-A_i dx^i)^2+h_{ij}dx^i dx^j]$. Assume a fixed reciprocal path of optical length $L$ and shift integral $a$. In units $c=1$ its travel times are $L+a$ and $L-a$. Choosing the path to coincide with the reference spatial geodesic is an apparatus assumption. It may require guides. No station knows the chart synchronization.

Two repeated X sends give $q=\Delta Y_{\rm rec}/\Delta X_{\rm send}=N_y/N_x$. For one forward and one backward transmission form
$$
 F=Y_{\rm rec}-qX_{\rm send},\qquad R=Y_{\rm send}-qX_{\rm rec}.
$$
Then
$$
 C=(F+R)/2=v-qu+N_y a,\qquad P=(F-R)/2=N_y L.
$$
For independent events at X and Y, $Y-qX-C=N_y(t_y-t_x-a)$. A coordinate change $t\mapsto t+\chi$ adds $\chi_y-\chi_x$ to $a$, exactly canceled by the origin terms. For a target edge at G, Y schedules
$$
 Y_* = qX_* + C + G\sqrt q .
$$
This realizes $G=\sqrt{N_xN_y}(t_y-t_x-a)$. It requires a committed $X_*$. If X aborts, a past calibration cannot certify launch. The advance schedule is a conditional prediction. An arbitrary unannounced event instead requires a fresh causal message identifying its stamp or subsequent reconstruction.

For a power mean $M_\eta(x,y)=[(x^\eta+y^\eta)/2]^{1/\eta}$, the last term is $Gq/M_\eta(1,q)$. Thus equal pooling of the two inverse eighth powers costs no additional messages. The first rate-sensitive separation is quadratic because
$$
 \log\frac{M_\eta(N_x,N_y)}{\sqrt{N_xN_y}} =
 \frac{\log\cosh[(\eta/2)\log q]}{\eta}
 =\frac{\eta}{8}(\log q)^2+O((\log q)^4).
$$
At η=−8 a rate ratio differing by 0.001 gives about one part per million. A selection principle is needed. For example, requiring a symmetric mean with $M(x,x)=x$ to preserve multiplication *component by component* forces $M(x,y)^2=M(xy,xy)=xy$. This extra composition law favors the geometric rule. It does not follow from these messages.

## Reversing a signal and going around a loop

The clock maps $X\mapsto qX+C$ compose around a triangle to a displacement $N_x\oint A$. The same shift appears when a two-leg relay replaces a direct edge, converted to the initial unit. The test with a shift .04 on each leg gives .12 for all 27 starting stamp and rate cases. Local pair offsets need no global clock, but the path matters.

With arbitrary additional delays $d_+,d_-$, the decoded offset is biased by $N_y(d_+-d_-)/2$ and P by $N_y(d_++d_-)/2$. Repeated timestamps cannot break the replacement $a\mapsto a+e$, $d_+\mapsto d_+-e$, $d_-\mapsto d_-+e$. The differential-delay test uses signed deviations from a nominal propagation law. The negative deviation represents a shorter path or a residual delay after calibration, not a signal exceeding the local light cone. Equal unmodeled forward and return delays impair the length estimate alone. In the weak uniform curl model of [0370](../LAW-0370/vector.md) fastest-ray bending reduces both delays by $L^3|\mathbf n\times\mathbf B|^2/24$ to second order. The two-way offset thus retains the reference clock correction to that order. A one-way fastest-ray gate using the unbent length needs an independent measurement of that length.

## Finite schedule and results

X commits its future trigger 16 local units after its initial send. Y returns a packet 2 local units after the first reception, and X sends again at +8 reporting its receipt of the return. Each packet needs at most four signed 32-bit stamps at step $2^{-24}$ with ordering implicit. Leading edges are time-tagged. Allow 128 bits at 1024 bits per sender unit and one unit of processing. With rates in [.98,1.02], the smallest response gap is 2 local units, accommodating even the maximum serialization time .131 in receiver units. The final calibration arrives by chart time $8/.98+1.201<9.37$. The earliest X trigger is at $16/1.02>15.68$. This budget assumes local deterministic delays, stable clocks, full-duplex links and no bit errors. The evaluator rounds readings and scheduled edges, using floating arithmetic between them. No microscopic work or noise budget for the clocks is derived.

Each cell shows the number passing a 2 ppm error threshold among 108 deterministic settings with G=2. Under the clock drift test the geometric rates of the spacetime remain fixed. The instrument at Y changes frequency after the second receipt. The spatial column uses the linear lapse profile.

|History|Scheduled edge|Worst edge error in ppm|Ruler|
|---|---:|---:|---:|
|Stationary|108|.039001|108|
|Equal extra delay .001|108|.044902|0|
|Opposite delay deviations ±.00005|0|25.512695|108|
|Y drifts +20 ppm|0|91.589818|108|
|Missing final packet|0|No delivery|0|

With η=−8 the new schedule succeeds 108/108 with worst error .037555 ppm. Keeping the geometric schedule succeeds only for the 36 equal-rate settings. This extension reuses the original settings. The timing test concerns an edge, and hence the location of the cutoff. It supplies no stochastic mechanism for a taper or choice of the endpoint mean.

## Spatial distance independently

The local rest-space length along the guide is $\ell= L\int_0^1N(s)ds$, with s fractional optical distance. The endpoint reader uses $P(1+1/q)/2$. Adding a proper clock Z at the optical midpoint gives $q_z=N_z/N_x$ from two more X sends on a parallel link. Z relays their receive stamps to Y, adding four transmissions in total, before the trigger. Simpson integration gives $P(1+4q_z+q)/(6q)$. Midpoint placement and the light law are supplied.

For $N(s)=(1-s)N_x+sN_y+4b s(1-s)+16d s(1-s)(2s-1)^2$, the true length divided by L is $(N_x+N_y)/2+2b/3+8d/15$. Eight-point Gauss quadrature agrees within $10^{-12}$ in every case. At $(b,d)=(0,0)$ both estimates pass all 108. At (.003,0) only the midpoint reader passes all 108. At (.003,.003) both fail all 108, with exactly the same endpoint and midpoint timestamps as the quadratic case. Proper length increased by .0016 in optical units. Even noise-free finite station records can miss the interior geometry.

This protocol recovers a relative duration using prior local ticks and a spatial interval using light records plus interpolation. It supplies the matter clock law and a stationary metric. Neither absolute scale emerges from unlabeled order alone. A fundamental metric with the same records remains possible.
