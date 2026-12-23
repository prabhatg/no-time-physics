# H12 · A return clock with a fixed noise strength

## What binds and what ticks

For a localized stationary system with conserved stress and vanishing surface flux, integrate $\partial_j(x^k T^{ji})$ over space. The result is $\int T^{ki}d^3x=0$. A periodic isolated body gives the same result after averaging over a period. Thus kinetic stress needs a balancing contribution. The stream-only model in [0448](../LAW-0448/README.md) has no such term. This is the von Laue balance condition, with the related dynamical virial obstruction identified by [Agent B](https://github.com/prabhatg/no-time-physics/pull/951).

**The balance alone cannot set a clock resolution.** For a nonrelativistic potential proportional to $-r^{-p}$, $0<p<2$, the virial relation $2K+pV=0$ gives $K=pB/(2-p)$ with binding $B=-(K+V)>0$. At the same binding, $p=1$ gives $K=B$ and $p=3/2$ gives $K=3B$. Thus even the kinetic energy associated with the balancing stress is ambiguous. We test the additional conjecture that the *mass deficit* itself counts the action available to complete binding exchanges.

### Rule fixed before scoring

* One clock domain per isolated bound object. $E$ is ground-state rest energy, $B$ the deficit relative to separated protons, neutrons and electrons. In this convention $E=\sum_i m_i c^2-B$. Neither the constituent masses nor $B$ are derived here. Free elementary carriers have no such channel.
* Assign one completed return per $\hbar$ of binding action in expectation. If $n$ is the number of reference counts of calibrated action per energy $t_0$, each interval has independent Poisson count with mean $Bt_0/\hbar$. Put $T=nt_0$, $r=B/\hbar$. Distinct unbound atoms have independent returns. Take $B$ and $E$ as the same domain labels on both energy branches.
* The internal clock advances by $\tau=\hbar/E$ per return. The complementary deterministic fraction $d=1-B/E$ makes the calibrated mean duration $T$. Assume $0\le B<E$. A phase reference and start and stop events are supplied. The clock reading is

$$
\Theta_T=dT+\tau N_T,\qquad N_T\sim {\rm Pois}(rT),\quad
\mathbb E\Theta_T=T,\qquad {\rm Var}\,\Theta_T=\hbar B T/E^2.
$$

The rms resolution is proportional to $\sqrt{T}$, distinct from the deterministic count step. At fixed constituent proportions and density the model would give variance proportional to inverse volume if the *whole* object were a domain. No separate spatial grain or new fit parameter. The return length $c\tau$ is a conversion using an assumed light speed. It is not the force-law grain from 0440.

## Propagation

Let $H$ be the time-independent internal Hamiltonian during a free interval. Use $U=\exp(-iH/E)$. Summing the Poisson weights of the commuting phase advances gives

$$
\dot\rho=-id[H,\rho]/\hbar+r(U\rho U^\dagger-\rho).
$$

For a gap $\Delta E=\hbar\omega$ write $x=\Delta E/E$. With positive phase convention,

$$
\langle e^{i\omega\Theta_T}\rangle=
\exp\{i\omega T+rT(e^{ix}-1-ix)\},\qquad
\boxed{\Gamma=2(B/\hbar)\sin^2(x/2)},\quad
\delta\omega=(B/\hbar)(\sin x-x).
$$

The rate has units of inverse time. At small gaps it is $B(\Delta E)^2/(2\hbar E^2)$, with an absolute correction at most $r x^4/24$. The variance gives the same leading rate. The time-noise generator has Milburn's phase jump and a compensating drift. The leading double commutator is familiar from clock uncertainty models. The testable addition here is **two separate energy scales**, $B$ for event frequency and $E$ for phase per event, with a specified domain rule. Neither the exponential waiting statistics nor the one-action choices follow from stress balance.

For each history all spectral populations of $H$ are fixed, so every moment of energy is conserved. Entropy of an ensemble can grow by mixing unitaries. If a counter is accessible the phase can in principle be undone. Treating the returns as inaccessible is an explicit assumption about records. No heat production follows from this entropy statement.

### How much freedom survives?

At fixed mean contribution one can replace $(r,\tau)$ by $(r/m,m\tau)$. The low-gap rate increases by $m$. Evenly spaced returns with uniformly random initial phase have the same mean count but a variance at most $1/4$ at every duration. Their contrast stays above $|\cos(x/2)|$. Finite clock resolution alone implies no secular rate.

Conversely take iid random nonnegative steps $D$ of mean $\tau$ at the **same Poisson rate**. For $0\le\omega D\le\pi/2$, Jensen gives $\Gamma_D=r\mathbb E[1-\cos(\omega D)]\ge\Gamma$. Even on $[0,\pi]$, $1-\cos y\ge 2y^2/\pi^2$ gives $\Gamma_D\ge4\Gamma/\pi^2$. The [data](data.md) therefore test an entire bounded-mark class. Without a support restriction a distribution concentrated on 0 and $2\pi/\omega$ can erase the effect at one chosen gap. It uses the calibration gap and can fail at another transition.

## Does the clock define time?

At a gate set by the $m$-th **internal** return the arrival time has a gamma distribution with shape $m$ and rate $r>0$. Relative to the launch phase,

$$
\langle e^{i\omega\Theta_{T_m}}\rangle=e^{imx}(1-i\omega d/r)^{-m}.
$$

At nominal duration $m/r$ the apparent rate is $(r/2)\log[1+(\omega d/r)^2]$. This differs dramatically from the fixed-interval result. At fixed count the return contribution is deterministic. Subtracting a simultaneous reference phase changes the expression again. For strontium the uniform drift supplies 99.06% of mean time. The hypothesis uses an independent reference to define the Poisson exposure and the Ramsey gate. It does not generate time from returns alone.

A fundamental time coordinate with the same random unitaries reproduces all records, even with arbitrary pulse controls. An imposed evolution with a ruler reconstructed by signal counting or a relational clock with supplied background distances can have the same statistics. Round-trip counts give a distance only with a calibrated path, propagation speed and reflection. Replacing the clock with another mass changes the variance of a range reading by $c^2{\rm Var}(\Theta_T)/4$ for a single return and ideal light. The path itself is unchanged. The echo in [lab.md](lab.md) separates two histories of noise, leaving these choices of origin tied.
