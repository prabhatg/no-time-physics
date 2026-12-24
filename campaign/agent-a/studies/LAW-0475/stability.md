# A sharp two-slot test below the optimum

For $N\ge2$ choose two distinct positions uniformly. Let q be the probability that both are empty. At a central calibration define

$$
 q_*=\frac{4Ne-1}{4(2N-1)},\qquad
 \varepsilon=\frac23+\frac{2(1-2e)}{3(2N-1)}-p .
$$

Then

$$
 -\frac{3(N-1)}4\varepsilon\ \le\ q-q_*\ \le\
 \frac{3(4N-3)}{16(N-1)}\varepsilon .
$$

A loss of 0.001 at three slots and e=1/4 permits exactly $[0.0985,0.10084375]$. These are bounds on population probabilities. Substitution of noisy empirical estimates without a joint confidence analysis is unsafe. At a nonzero deficit the pair is sampled uniformly, since bounds on the average need not control every labeled pair.

## Signed certificate

Use [LAW-0474 construction B](../LAW-0474/theorem.md). At an output with z zeros, split its weighting into the idle draw of mass $N-z$ and active draw of mass $2z(N-1)$. At z=1 the parent construction has a single coupled draw. In the signed version set its entire contribution to zero. Else replace the two masses with

$$u_z=(N-z)(1-z)/4,\qquad v_z=3z(z-1)/4.$$

Where the original weight is positive the multiplying ratios are between $-(N-2)/4$ and $3/8$. In fact the idle multiplier is $(1-z)/4$ for $z<N$, and the active one $3(z-1)/[8(N-1)]$ for $z\ge2$. The zero-mass branches remain absent. Thus if S is the parent nonnegative sum and T the signed sum, then $-(N-2)S/4\le T\le3S/8$.

To compute T keep the exterior of a support of size s fixed, with $z_0$ exterior zeros. With l zeros inside, $z=z_0+l$, the moment multiplied by the alternating sign is

$$
 \frac{(N-z)(1-z)+3(z-1)(z_0\,3^{-s}-l\,3^{1-s})}{4}.
$$

This follows by placing the active root outside or inside the support. Sum over l with weights $(-1)^l\binom sl$. For $s\ge3$ this annihilates a quadratic. At $s=2$ the quadratic term cancels and the second difference vanishes too. At $s=1$ the difference is $N/4$. The constant column has weight $N(1-z)/4+z(z-1)$. With $\beta$ the mean singleton coefficient in the parent convention, $p=2(1-e)/3-2\beta$. Therefore

$$
\begin{aligned}
 S &=3N(2N-1)\varepsilon/2,\\
 T &=N/4-N^2 e/4+N(N-1)q+3N^2\beta/4\\
   &=N(N-1)(q-q_*)+3N^2\varepsilon/8 .
\end{aligned}
$$

Insert these expressions into the two inequalities. This proof of pair rigidity is independent of the full distribution argument. [Lean](Work.lean) checks the signed-column cancellation, ratio arithmetic, summation and final inference under the stated identities.

## Attaining both slopes

At e=1/4 mix whole blocks with weights a on the one-exception source, b on the listener and c on a third source, with $b=1-a-c$ and $a_0=N/(2N-1)$.

|Bound|Third source|a|c|
|---|---|---|---|
|Lower|Listener on N−1 slots, uniform fixed nonempty flag at a random remaining position|$a_0-3N\varepsilon$|$3N(2N-1)\varepsilon/2$|
|Upper|All empty|$a_0+3N\varepsilon/[2(N-1)]$|$3(2N-1)\varepsilon/[4(N-1)]$|

The lower third source has $(e,p,q)=((N-1)/(2N),2/3,(N-2)/(4N))$. The upper one has $(1,0,1)$. Substitution attains the bounds whenever the three weights are nonnegative. The size of this neighborhood depends on N. No claim of global sharpness far from the optimum follows. [Rational checks](signed.py) test both endpoints through 32.

## A second inequality on excluded settings

Let H be the event that each logical word is uniform and choose its two values independently and fairly per slot. A zero-free output has z=0, so the parent B certificate puts its entire weight N on the row with all its own flag signs positive. This coincides with the row at H, because the projected kernel at a nonempty position uses only its own sign. All other rows have nonnegative weight. Consequently

$$
 P(K=0\mid H)\le S/N=3(2N-1)\varepsilon/2 .
$$

At N=3 and loss 0.001 this is at most 0.0075. A three-node test can evaluate it on a separate set of raw words without fitting a hidden selector. It assumes the same conditional kernel and does not by itself rule out all classical sources.

## Numerical cross-check

[Independent optimization](sweep.py) uses the LAW-0473 integer row builder and SciPy HiGHS. For N from 2 through 8 it minimizes and maximizes each of 42 histogram bins, then the pair and the all-empty tail at deficit 0.001. All 84 optimal endpoints match within $10^{-7}$. The other 28 runs give [sensitivity estimates](sweep.log). The rare tail is comparatively fragile. For N=8 at e=1/4 its exact optimum is $7/(15\cdot256)$, approximately 0.001823, but the numerical range at loss 0.001 is about 0.001214 to 0.003417. These floating-point runs are checks, not the proof.
