# Can coherent repair avoid leaving a detectable imbalance?

[Initial targets](gate.md) · [Lean reductions](Work.lean) · [Exact certificates](exact.py) · [Numerical search](exposure.py)

## Resource model

Use N ≥ 4 binary switches on a ring. Right is 1. A defect is an unequal neighboring pair, so the wall count D equals the number of imbalanced receivers. Start in the all-zero state or just after forcing one switch to 1. Success means all ones. Any auxiliary space, including the matter, may be present. Off-diagonal blocks of the Hamiltonian between distinct switch strings may change **one bit only**, with the full block for each neighboring pair bounded in operator norm by ℏg. Within blocks allow arbitrary dynamics. This restriction is on support in configuration space. It does not require spatial locality of the controls and does not give a propagation speed for information. The local construction in [dynamics](dynamics.md) imposes more structure.

First consider unitary evolution or additional dephasing that preserves all switch populations. Then add continuous monitoring of disagreements. The registered event rate operator must dominate κD with block-diagonal effects. Unobserved detector backaction must preserve the diagonal observables used below. This includes missed QND counts. An unobserved reset does not satisfy this assumption.

## A local witness that ignores isolated flips

Let F be the sum, over the N length-three consecutive windows, of the bit given by majority vote. An isolated flip from perfect alignment leaves F unchanged. The all-ones state has F = N. Write $d_x$ for D on string x and $r_x$ for the square root of its probability. For a mixed state purify without touching the switches. The magnitude of current from x to y is at most $2g r_x r_y$.

For one window, fix all outside bits. The only edges changing its majority are between the three states with one 1 and their three complements. In the order 100, 010, 001 and their complements the edge matrix is all ones off the diagonal and zero on it. The internal defect counts in each group are 1, 2, 1. Write $\varphi=(1+\sqrt5)/2$. The positive weights $(1,\varphi-1,1)$ on each group satisfy

$$
\sum_{j\sim i} w_j=\varphi d^{\rm window}_i w_i.
$$

Apply $2r_ir_j\le(w_j/w_i)r_i^2+(w_i/w_j)r_j^2$ on each such edge. This bounds the sum of the absolute currents for one majority by $g\varphi$ times the expected internal defects. The coefficient is attained in the six-variable quadratic inequality. We do not assert that all windows can attain it together. Each physical wall occurs in exactly two windows. Therefore

$$
\left|\frac{d\langle F\rangle}{dt}\right|
\le 2\varphi g\langle D\rangle,\qquad
g\int_0^T\langle D\rangle dt\ge \frac{N p_{\rm full}}{2\varphi}.
$$

The initial F vanishes. For an imperfect start subtract its initial expectation from $N p_{\rm full}$. The right side uses the probability of full reversal at the deadline, without conditioning on a detector. Time-dependent rates can be kept inside the integral. This bound tolerates arbitrarily slow dynamics. Virtual defects of small probability must then contribute for long enough. If the constraint D = 0 holds exactly at all times, single-bit dynamics cannot implement repair.

For [half-filled matter](matter.md) this implies the excess **matter energy integrated over time** is at least $\Delta N p_{\rm full}/(2\varphi g)$ for constant J,m. At N = 12 and m = 0 it exceeds $1.08 J/g$ for perfect reversal. No lower bound on heat, total work or net delivered energy follows.

## Exponentially small probability of a silent repair

Take the unnormalized state on histories with no registered alarms. Its trace is the probability of silence. Let $W_x=e^{\lambda F_x}$, $u_x=\sqrt{W_x}r_x$ and $k=|F_x-F_y|$. A flip affects at most three windows, so $0\le k\le3$. The absolute contribution of this edge to the Hamiltonian derivative of the weighted trace is at most

$$
2g u_xu_y\,2\sinh(k\lambda/2)
\le 2g u_xu_y\,k\,\frac{2\sinh(3\lambda/2)}{3}.
$$

Here $k$ is at most the number of changed windows. Reuse the six-state inequality with u. The alarm loss contributes at most $-\kappa\sum_x d_xu_x^2$, by the unnormalized no-count equation. Thus the weighted trace cannot increase if

$$
\frac{4\varphi g}{3}\sinh(3\lambda/2)\le\kappa.
$$

It begins at one. The target alone contributes $e^{\lambda N}$ times the joint success probability. For any fixed deadline,

$$
\boxed{\Pr(\text{all right and no alarm})\le e^{-\lambda N},\quad
\lambda=\frac23\operatorname{asinh}\frac{3\kappa}{4\varphi g}.}
$$

For a varying drive use a certified lower bound for κ/g throughout. Auxiliary dynamics and diagonal energy controls are unrestricted. Observed and missed measurement effects must satisfy the stated conditions. Dividing by the silence probability would invalidate the advertised bound. No inference about the same trajectory in the absence of monitoring is required.

## Finite twelve-switch improvement

For t > 1 define $M_{xy}=t^k-t^{-k}$ on allowed single flips and zero elsewhere. A positive vector v with $Mv\le(\kappa/g) Dv$ suffices. Indeed, weighted arithmetic-geometric mean bounds the quadratic form of M on u by the diagonal sum with coefficients $(Mv)_x/v_x$. This repeats the same monotonicity proof with $W=t^{2F}$.

At κ/g ≥ 1 the [search](exposure.py) proposes a rational t and integer vector. A [separate verifier](exact.py) recomputes every majority and wall count from bit strings, clears denominators with $(ab)^3$ for $t=a/b$ and checks every row in integer arithmetic. No floating-point eigenvalue is used as proof. The vectors are [all strings](witness0.txt) and [pinned first bit](witness1.txt).

|N = 12|Rows|t|Joint probability upper bound|
|---|---:|---:|---:|
|Analytic, κ/g = 1|All|$e^{\lambda/2}$|.02768624|
|All single flips|4,096|11688/10000|.023673|
|First switch pinned throughout|2,048|11815/10000|.018264|

The pinned case starts immediately after a single local deletion. Its stronger bound cannot be used if other switches have already changed or the pin is released. The exact calculation certifies sufficient constants and does not prove optimality.
