# Counted kicks predict a ground reading

[Protocol](order-plan.md) · [Independent recurrence and spectral checks](order.py) · [Results](order.log)

## A discrete work identity

Assume identical local updates on successive dependency layers. One port can use only a counter, a signed amplitude multiplier and a meter. Let C be a real symmetric contraction with spectral radius below one and define $S^2=I-C^2$. Before a kick put $p_n=Cq_n-q_{n-1}$. Add $f_n$ to p and evolve by the canonical LAW-0344 step. Thus
$$
q_{n+1}=2Cq_n-q_{n-1}+f_n,\quad
H_* = (p^Tp+q^TS^2q)/2,\quad
\Delta H_* = f_n^Tp_n+\|f_n\|^2/2 .
$$
The free step preserves $H_*$ by direct expansion. The signed meter is local for a one-site source and can return work to its reservoir. For a quantum impulse this formula gives mean work with the pre-kick mean p. Directly measuring p after each step could disturb the system. One needs a calibrated source energy difference or repeated separate estimates. The computation compares exact expectations, with no finite shot guarantee.

For a centered initial state let $W_{r,N}(u)$ be the excess conserved energy following kicks $r^n u$, $0\le n<N$, $-1<r<1$. In a mode with $c=\cos\theta$, the free step multiplies $p+i\sin(\theta)q$ by $e^{i\theta}$. The scalar unit-port result and infinite limit are
$$
W_{r,N}=\frac{|1-r^N e^{iN\theta}|^2}{2(1-2rc+r^2)},\qquad
W_r=\frac{1}{2(1-2rc+r^2)} .
$$
A general port adds these works weighted by squared projections. In unit action the minimum-energy position covariance is $X=(2S)^{-1}$. Completing the square and integrating the two arctangents at the endpoints gives
$$
u^TXu=\frac{2}{\pi}\int_{-1}^{1}W_r(u)\,dr .
$$
Thus a detector may sum work without resolving eigenmodes, even when the port sees a mixture. Alternating signs supply the response near the other edge of the discrete band. A covariance between two ports follows by polarization given additional synchronized joint drives.

## Finite forecast with uniform error

Use $\phi_j=(j+1/2)\pi/M$ and $r_j=\tan(\pi/4-\phi_j/2)$ for $0\le j<M$. Predict $M^{-1}\sum_j(1+r_j^2) W_{r_j,N}$. For infinite trains the weighted integrand per mode is $1/[2(1-c\cos\phi)]$. Write $g=\sqrt{1-c^2}$ and $b=c/(1+g)$. Relative to $1/(2g)$ this function is
$$
\frac{1-b^2}{1-2b\cos\phi+b^2}=1+2\sum_{k\ge1} b^k\cos(k\phi).
$$
The midpoint average of the cosine vanishes except at $k=2M\ell$, where it equals $(-1)^\ell$. Therefore the infinite-train estimate divided by the truth is exactly $(1-d)/(1+d)$ with $d=[(1-g)/(1+g)]^M$. Each finite drive changes its positive term by at most a fraction $2a+a^2$ for $a=\tan^N(\pi/4-\pi/(4M))$. The relative error for every port of nonzero variance is bounded by
$$
2d/(1+d)+2a+a^2
$$
evaluated at the smallest allowed g. This analytical bound covers exact arithmetic. It does not cover drift, lost kicks or imperfect gains.

For M=256 and N=1536 the bound at $|c|\le .9999$ is **0.15935%** rounded up. The largest error on 201 checks is 0.13597% to five decimals. On the 13-site path the source prediction 0.6046914449 compares with ground variance 0.6046914828. Stored and spectral energies agree with the source within $2.4\times10^{-15}$ absolute. An initial diagnostic used .48 per hop for the front, corrected to $2C_{i,i+1}=.96$ as required by the recurrence. A disconnected site stays silent and the final kick propagates at most one edge per subsequent step. The score and design were unchanged by this diagnostic correction.

At .999999 the protocol undershoots by 65.30%. Doubling just the positive-r half undershoots by 90.99% at −.99. A stationary Gaussian with triple ground covariance gives the same mean work on **every** train. Its occupation is one per mode, thermal with respect to equal mode number weights, generally outside a common-temperature ensemble for $H_*$. Independent fluctuation measurements are indispensable.

## Inputs and scales

Each port costs 393,216 kicks across 256 preparations before repetition for statistics. The multiplier and parity flip advance on successive records. A path needs nearest-neighbor recurrence and stored previous data. No seconds or meters occur in the estimator. Equal dynamics per layer, launch index, source gain, sign reference, reset, action unit, the band promise and a work standard for $H_*$ are supplied. A superposition of unsynchronized local counters need not furnish these layers. A continuous generator for the same free step can instead weight each mode energy by $\theta/\sin\theta$ per unit step, changing the work functional. A measured heat or stress therefore needs its own identification. The distance check gives a causal hop limit only. Neither absolute duration nor spatial length follows. A fundamental metric with the same records is allowed.
