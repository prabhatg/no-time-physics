# Independent audit · Can a finite detuning scan identify event order?

I received the [decision record](gate.md) and the question about synchronized updates, ordinary timed alternatives and finite samples. I derived the following independently of the main evaluator. [mathcheck.py](mathcheck.py) uses the Python standard library. This audit concerns identifiability and includes no empirical score.

## A clock-free race has an exact timed implementation

Write $A=m+d/2$, $B=m-d/2$ for positive angular splittings, $s=f\min(A,B)$, $0\le f\le1$. Private updates and the common update have weights $(A-s,B-s,s)/\sin\theta$. For a matrix element with excitation-number differences $u,v\in\{-1,0,1\}$ choose the positive-phase convention. Its complex generator is

$$
z_{uv}=\frac{(A-s)(e^{iu\theta}-1)+(B-s)(e^{iv\theta}-1)+s(e^{i(u+v)\theta}-1)}{\sin\theta}.
$$

Use independent exponential arrivals with these weights as rates and add a reference of rate $R$. Integration of the minimum waiting time gives each winner its weight divided by total weight. Renewal then gives the entire label sequence, also under causal changes to weights at record boundaries. No waiting-time measurements are needed. For one reference count the first-step recursion gives $F=R/(R-z_{uv})$. For $N$ counts it gives $F^N$. This equals averaging $e^{tz_{uv}}$ over the gamma distribution of the time of count $N$. Using a scheduled time $N/R$ instead would change the experiment. An echo sign reversal at the halfway count conjugates the second factor, leaving the magnitude unchanged for equal halves. Reversing a stored history exactly is a different physical operation.

In the relative element, $z_{1,-1}=id-\Gamma(d)$ with $\Gamma(d)=\alpha[2m(1-f)+f|d|]$, $\alpha=\tan(\theta/2)$. Even smooth coherent motion at $\alpha=0$ has reference-induced loss away from resonance for finite $N$. On resonance, a balanced sequence AB or BA followed by one reference tick per block preserves relative coherence for any angle despite privately ordered operations. It needs a controller retaining the incomplete pair. It fails an intervention inside that block. Diagonal kicks conserve the bare energies and the common process can use shared randomness without signalling at fixed settings. No energy balance fixes $f$. A rule that adjusts the local *joint* schedule to remote, freshly chosen settings would need a separate causal implementation.

## Constructive counterexample for every finite grid

The absolute value cusp motivates scanning the relative splitting. A finite scan alone **cannot separate this law from analytic timed dynamics**, even if every off-grid single-clock calibration is imposed. Here is a family of smooth, completely positive timed rivals, for fixed mean $m$, angle and $f$. Each rival knows the finite set of test settings before construction. The extra functions are a cost. This is a possibility proof.

Take distinct grid points $k\in(-2m,2m)$. Include zero. Construct one generator for each point.

1. At a positive node $k$ replace $s$ throughout the generator by $s_k=fAB/[A+B((d-k)/k)^2]$. This is at most $fB$. For $d<0$ the square is at least one and it is also at most $fA$. For $d\ge0$ the first bound already implies the second. At $d=k$ it is exactly $fB$. For a negative node interchange A and B. Thus all private rates stay nonnegative and each individual clock has its original complex drift everywhere.
2. For the central node use private rates $(1-f)\omega_i/\sin\theta$ at the original angle with $\omega_i=A,B$. Add a common Poisson process of rate $fm/\sin\theta$ with angles

$$
a_i=2\arcsin\left(\sqrt{\omega_i/m}\sin(\theta/2)\right).
$$

These are real analytic on the open interval because $\omega_i<2m$ and $\theta\le\pi/2$. Add local diagonal phase velocities $f[\omega_i-m\sin(a_i)/\sin\theta]$. Since $m(1-\cos a_i)=\omega_i(1-\cos\theta)$, the single-clock complex drifts are exact. At zero the extra velocities vanish and both angles are $\theta$. This branch permits different kick angles off resonance and a commuting Hamiltonian correction. It preserves populations and the specified bare energy distribution.
3. Let $L_k$ be the Lagrange cardinal polynomial at $k$. Blend these **generators** with weights $L_k(d)^2/\sum_j L_j(d)^2$. The denominator is positive since $\sum_jL_j=1$. This is an analytic convex mixture implementable with independent Poisson streams and local phase terms. At every grid point only its own generator is active.

The rival therefore matches the full channel, including two-excitation coherence and all count-based reference transforms at the grid points. It matches compositions with arbitrary interleaved operations if settings switch instantaneously among grid values and streams are memoryless. It does not guarantee matching continuous ramps, off-grid joint observations, or hidden controller resources. It assumes a joint apparatus with access to the chosen detuning. Strict spacelike locality under independently chosen settings would be another premise. The test program finds distinct relative damping 0.10000000 versus 0.09061871 at an unused point in mean-frequency units.

## What could still be tested?

- If an independent calibration gives $|\Gamma''|\le M$ on $[-h,h]$, twice integrating the second derivative bounds $|\Gamma(h)+\Gamma(-h)-2\Gamma(0)|\le Mh^2$. The proposed cusp gives $2\alpha f h$. With a simultaneous absolute error $\epsilon$ per estimate, reject the smooth class if the observed magnitude exceeds $Mh^2+4\epsilon$. Guaranteed separation of the two error bands needs $2\alpha f h>Mh^2+8\epsilon$. These are bounds on the inferred generator, so first account for reference jitter and uncertainty in detuning. The result identifies a failed smoothness bound only.
- For a common Gaussian phase diffusion rival calibrated on single and relative coherences the sum coherence has phase velocity $A+B$. The kick law gives $\mathrm{Im}\, z_{11}=A+B-2s(1-\cos\theta)$. At equal gaps, $f=1$, quarter turns, this vanishes. Measuring it requires a calibrated phase reference and preparation spanning two excitations. An ordinary common Poisson driver reproduces the change exactly.
- The shared minimum can be generated by shared Poisson marks of intensity $1/\sin\theta$ per unit frequency per unit time. Both devices sample the same uniform frequency marks up to a common upper cutoff, and each accepts marks below its own local splitting. Use a fraction $f$ of shared streams and the rest independent. No station needs to learn the other's threshold. Paired marks can be distributed in advance for matched interrogation windows. The acceptance rule is nonsmooth, yet the underlying dynamics uses ordinary time. A detected cusp would therefore not determine the ontology of time.
