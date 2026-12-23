# How to turn a relational record into an energy exchange

## State and one event

Two massive terminals live in a connected, reciprocal network with positive edge costs. Let N be the minimum of $\sum_e R_e j_e^2$ over flows carrying one unit between terminals. This effective resistance can be measured by injecting a unit current and reading the voltage difference. In series it counts unit links. The resistance is a dimensionless reading, not a count of meters. A normalized flux q costs $Nq^2/4$ by homogeneity. Supply a linear drive $-q$. The pair has $M=m_1+m_2$, $\mu=m_1m_2/M$, $\eta=\mu/M$. Write the energy as

$$
W(N,q)=C(Nq^2/4-q)=C\left[N(q-2/N)^2/4-1/N\right].
$$

This cost is postulated. It gives $q_*=2/N$ and $U=-C/N$ without adding a separate Newton potential. The observed radial coordinate is $r=LN$. On a chain no background length enters N. To model an orbit we **also** supply a Euclidean vector x with $|x|=r$, an inertial kinetic law and a rule for changing the network to follow the orbit. The inverse construction does not derive a three-dimensional embedding, light rays or a common metric. See [the four-point obstruction](geometry.md).

The primitive evolution index is an ordered update. A sweep lasts N units, with $N^2$ uniformly staggered opportunities. Counted elapsed time is $\Delta t=h=(L/c)N^{-1}$. The normalization L/c and the comparison to an atomic clock are supplied. Noninteger counts denote an effective continuum rate. Each opportunity is postulated to reset the **entire** common flux. A fresh outgoing register gets the signed change in flux and the relaxation energy. With identical incoming and outgoing distances it has a null symbol. This is an open receiver model, with no thermal or quantum preparation law for the archive.

Let $a=N_0,b=N_1>0$. For a relative position and momentum step set

$$
x_1-x_0=h(p_1+p_0)/(2\mu),\qquad
p_1-p_0=-\frac{h C}{L a^2}\frac{x_1+x_0}{r_1+r_0}.
$$

The impulse acts equally and oppositely on the terminals. The direction factor is a discrete gradient with dot product $r_1-r_0$ against the displacement. The magnitude comes from the incoming fixed-flux derivative $\partial_N W=C/a^2$. This implicit update is well defined locally for sufficiently small h away from collision by the implicit function theorem at h=0. State dependence of h is evaluated at entry. The continuous leading force is $-CL/r^2$ along the outward unit vector.

### A normalization error, preserved

[The lock](gate.md) took $C=\mu c^2$ and $L=2GM/c^2$, with G the measured value. **This gives twice Newton's force.** The independent mathematical reviewer found the factor. The frozen model fails before the timing test. Retain its external-orbit loss as a diagnostic only. The following checks are explicitly separate, without fitting pulsar data.

|Version|C|L|Force relative to measured Newton|Clock interval relative to A at fixed r|
|---|---|---|---|---|
|Frozen|μc²|2GM/c²|2|4|
|Half cost|μc²/2|2GM/c²|1|4|
|A, calibrate the bare coupling by static gravity|μc²|GM/c²|1|1|

The last line uses $2G_{\rm bare}=G_{\rm measured}$ only in the definition of L. This recalibration is a change to the locked interpretation. Static gravity measures the product CL. It does not determine L separately. A is the more conservative of these two repairs for timing.

## Exact exchange and what the record means

During the step the old flux is held, then reset at b. Its excess energy is an exact square,

$$
Q=W(b,2/a)-W(b,2/b)=C(b-a)^2/(a^2b)\ge0 .
$$

Because the midpoint kinetic work is $-C(b-a)/a^2$, we have

$$
\Delta K+\Delta U+Q=0,\qquad
\Delta(p_{\rm first}+p_{\rm second})=0,\qquad \Delta(x\times p)=0 .
$$

Angular conservation follows by expanding the product with midpoints. The impulse is parallel to the midpoint position and displacement is parallel to midpoint momentum. The recorder is a scalar internal store with no net mechanical momentum. Total energy includes its accumulated Q. The signed flux change can distinguish approach from recession given the incoming state. Distinguishability at finite temperature or in a quantum experiment has not been established. No autonomous cheap reset is assumed.

A common translation or boost cancels from x, relative momentum and N. Uniform rigid translation at fixed shape produces zero Q and no new signed evidence. Transverse motion that preserves separation also produces zero Q, even though the direction of a real tidal tensor rotates. This is a **radial** channel. It makes no prediction for spin transfer or deformation of finite stellar radii. No net drag on the center of mass. The proof is Galilean. Boosting escaping radiation would require relativistic energy and momentum bookkeeping.

**The strict off test fails.** Disabling the entire interaction removes the impulse by definition. If the distance changes during that interruption, reconnection needs a work term for the difference in stored energies. Freezing the record alone leaves $-\partial_r W$ at its old flux. At rest it has full static force with zero innovation. A reversible controller can implement the same static law using slope $C/(ab)$, giving $\Delta K+\Delta U=0$ exactly. More generally a convex combination with incoming-slope fraction α produces exactly αQ at the given endpoints. Thus irreversible processing predicts a specific excess loss only after a work-ordering postulate. It does not establish the necessity of irreversibility for attraction.

More broadly, in any model with event rate λ, no force between events and bounded mean impulse J per event, the mean force has norm at most λJ. If a static pair writes no events at all, that mechanism cannot supply nonzero static attraction. Our null transactions evade the bound only by continuing at nonzero cadence without new information. Stored stress, singular impulses and an independent clock are distinct assumptions. A fresh perfectly distinguishable register at each step cannot be inferred from arbitrarily small Q. For instance an autonomous orthogonal transition powered solely by Q above ground would require $Qh\ge\pi\hbar/2$ under the Margolus–Levitin assumptions. Q vanishes at a turning point to leading order.

## Time is independently underdetermined

* Event order and duration differ. Two unit links in series give N=2 and simple random-walk commute time 8 steps. Adding a dead end at the midpoint leaves N=2 but raises the commute time to 12. [Direct solution](graph.log). The same ruler can have different clocks.
* Replacing h by $f(N)h$ and multiplying only the positive square term in W by $1/f(N)$ leaves the settled force and flux unchanged. The reset energy becomes $Q/f(b)$, so the leading small-step loss per elapsed time is unchanged. In particular $f=N$ gives a constant tick. A resolved change held for one reset separates these accounts. Timing data measure the product of clock and response, unless one has an independent stiffness measurement.
* For $N^2$ independent shares each carrying $1/N^2$ of the energy and updating once per sweep, the low-frequency loss is $N^2$ times the common-reset result. The impulses occur far faster than the light crossing time. No signal can reset a global state that fast via a single causal crossing. The model uses a collective effective degree of freedom. A causal realization remains open.
* A fixed-time, fixed-distance simulator can implement precisely the same schedule using $N=r/L$. The matched origin likelihood ratio is one for either origin separately. This does not protect the chosen constitutive physics against data.

[Normalized map simulation](dynamics.py) · [6,000-step results](dynamics.log) · [Lean reductions](Work.lean) · [Solver checks](solver.log)
