# From counts to the clock constant

[Report](README.md) · [Decision record](gate.md) · [Lean](Work.lean) · [Exact checks](machine.py) · [Z3](checks.py)

Each step names the premise it uses and the Lean declaration that proves it. Speeds and distances are radar quantities in the observer's own ticks. The carrier's speed is the unit.

## 1. Records and premises

A probe carries a counter. A carrier leaves one probe and arrives at another. The records are the counts at emission and at reception. For two probes in a uniform relation, the count ratio $k_{A\to B}$ is B's count between two receptions over A's count between the two emissions.

* **X1, relay.** Carriers that leave one event toward the same partner arrive together, whoever emitted them.
* **X2, exchange symmetry.** Like probes in a mutual uniform relation have $k_{A\to B}=k_{B\to A}$.
* **X3.** Uniform relations exist: the ratio does not depend on when the carriers are sent.

Radar by A assigns an event with echo counts $t_1$, $t_2$ the time $(t_1+t_2)/2$ and the distance $(t_2-t_1)/2$.

## 2. One count ratio

Let B pass A when both read zero. A sends at T. B receives at sT and answers. A receives at s·sT by X2. A's radar puts the answer at

$$t=\tfrac12T(1+s^2),\qquad x=\tfrac12T(s^2-1),$$

so the radar speed and B's rate are

$$\beta=\frac{s^2-1}{s^2+1},\qquad \frac{sT}{t}=\frac{2s}{s^2+1}=\frac1\gamma,\qquad\gamma=\frac{s+1/s}{2}.$$

`radarRate`, `gammaBeta`. With s = 2 the counts are 12, 24 and 48, the speed is 3/5 and the rate 4/5.

By X1 a carrier that passes A at count a passes B at count sa when it travels one way, and a carrier that passes B at b passes A at sb the other way. Let one event have echo counts $(a_1,a_2)$ at A and $(b_1,b_2)$ at B. Then $b_1=sa_1$ and $b_2=a_2/s$, and

$$t_B=\gamma t_A-\gamma\beta x_A,\qquad x_B=\gamma x_A-\gamma\beta t_A,\qquad\gamma\beta=\frac{s-1/s}{2}.$$

`lorentzFromCounts`. This is the Lorentz map. Nothing went in except two count ratios and relay.

**Relay is composition.** X1 gives $k_{A\to C}=k_{A\to B}\,k_{B\to C}$. With $\beta(s)$ as above, $\beta(s_1s_2)=(\beta_1+\beta_2)/(1+\beta_1\beta_2)$. `composition`. Applied to a probe at rest with A and ahead of B, it gives approach as the inverse of recession.

**Out and back.** B recedes with ratio s and returns with 1/s. If B reads τ at the turn, A reads $s\tau+\tau/s$ at the reunion and B reads 2τ. With a the radar distance of the turn,

$$\Delta=\frac{2a(s-1)}{s+1}=\frac{2a\gamma\beta}{\gamma+1}.$$

`lostTicks`, `lostTicksGamma`. This step adds a premise: the tick is not changed by the turn.

**The loop of LAW-0488.** An event that B places at time 0 and distance a is placed by A at time γβa. `offsetLoop`. That is the offset a boost and a shift fail to commute by. In these units its coefficient is one.

## 3. Without exchange symmetry

Write $k_{A\to B}=\rho s$ and $k_{B\to A}=s/\rho$. The same steps give

$$t_B=\rho(\gamma t_A-\gamma\beta x_A),\qquad x_B=\rho(\gamma x_A-\gamma\beta t_A),$$

and B's counter runs at ρ/γ. `scaledFromCounts`, `scaledRate`. This is Einstein's undetermined factor φ(v).

Relay holds for each direction, so $\rho_{AC}=\rho_{AB}\rho_{BC}$. Then $\rho_{AB}=f_B/f_A$ with one number per probe. `scaleIsRate`. The freedom is one rate per probe and nothing more. If ρ is unchanged when the two probes are exchanged, then $\rho^2=1$ and ρ = 1. `selfInverse`, `symmetricScale`.

In one space dimension that is the whole freedom. In three, relay in every direction preserves the cone of carriers, and the Alexandrov and Zeeman theorem leaves the same single scale. That theorem is cited, not proved again here.

**Two beams.** A moving clock of rate ν₀ is driven by one beam from behind and one from ahead. Resonance needs laboratory rates $\nu_0\rho s$ and $\nu_0\rho/s$. Their product is $\nu_0^2\rho^2$. `twoBeam`. The published observable is therefore ρ² − 1.

## 4. When does exchange symmetry hold?

Take a medium in which carriers move at unit speed whatever the emitter does. machine.py traces every carrier.

* A clock made of a carrier bouncing across an arm ticks once per γ units of medium time. Two such clocks moving through the medium at any speeds have equal count ratios. `carrierClock`.
* A counter that keeps medium time has ratios 1/(1 − β) and 1 + β. Their quotient is γ², so ρ = γ. `absoluteCounter`.

So X2 says what the clock is made of. A clock built from the carrier alone satisfies it. A clock that is not has no reason to.

**Carriers that keep their emitter's motion.** With absolute counters both directions take $t/(1-\beta)$, so the ratios are equal. `emissionReciprocal`. Relay fails:

$$k_{AB}k_{BC}-k_{AC}=\frac{-\beta_1\beta_2}{(1-\beta_1)(1-\beta_2)(1-\beta_1-\beta_2)}.$$

`emissionDefect`. Exchange symmetry and relay are independent premises.

## 5. One constant for clock and gyroscope

Let H shift time, $P_i$ shift place, $K_i$ boost and J rotate. Write the brackets with free coefficients:

$$[P_1,K_1]=pH,\quad[K_1,K_2]=qJ,\quad[K_2,H]=eP_2,\quad[P_1,J]=rP_2,\quad[K_2,P_1]=0.$$

The Jacobi identity for $K_1$, $K_2$, $P_1$ gives $(pe+qr)P_2=0$. `jacobiTie`. With the signs of the decision record, $[K_i,H]=P_i$ and $[J,P_1]=P_2$, the boost and boost coefficient is minus the boost and shift coefficient. `oneConstant`. Z3 checks all 1,000 triples of the ten generators in three dimensions: Jacobi holds exactly when the two coefficients agree, for any common value including zero and negative values.

So a clock lag with commuting boosts is not a kinematics. Fixing the constant on a clock fixes the turn of a gyroscope.

**Finite turn.** Boost by u along x, then by w along y. The product is a boost times a rotation with

$$\cos\theta=\frac{\gamma_u+\gamma_w}{1+\gamma_u\gamma_w},\qquad\sin\theta=\frac{\gamma_u\gamma_w\,uw}{1+\gamma_u\gamma_w}\to\tfrac12uw.$$

`gyroTurn`, `gyroAngle`. For a kinematics with constant K the leading turn is ½Kuw. mathcheck.py finds coefficients 1, .25, 0 and −1 for K = 1, .25, 0 and −1. Carried round a circle by small steps, the gyroscope lags the orbit by γ − 1 per turn.

**Readout.** In a magnetic field, in units of the field rate, a spin turns at $(1+a)-\lambda(\gamma-1)/\gamma$ and the orbit at 1/γ. Here λ is the gyroscope coefficient over the clock coefficient. Their difference is

$$a+(1-\lambda)\frac{\gamma-1}{\gamma}.$$

`gyroReadout`. With λ = 1 the difference is the anomaly at any speed.

## 6. Mass, ruler and radar

**Mass.** This step adds a premise: the energy of a carrier scales as its count rate. A body at rest sends two opposite carriers of total energy e. A probe with ratio s then finds energies es/2 and e/(2s), total γe. The energy of motion falls by (γ − 1)e. `carrierEnergy`, `inertia`. This is Einstein's second 1905 argument in counts. If a different constant governed inertia, the published observable would be one minus the ratio of the two.

**Ruler.** A clock sends its carrier, speed 1, along a rod of rest length L that contracts by $q=\sqrt{1-\beta^2/c_2^2}$, where $c_2$ is the speed of the carrier that binds the rod. The round trip along the motion over the round trip across is $q\gamma$. `twoCarrier`. It equals one at a nonzero speed only if $c_2=1$. `sameCarrier`.

**Radar.** With one carrier, distance d with delay τ and distance d + x with delay τ − 2x give the same echo. `echoDegenerate`. With two carriers of speed ratio r, two reflector positions and one delay common to both, the four echo counts give r and the delay. `twoCarrierDelay`. Z3 shows the solution is unique. If the delay differs between the carriers in the proportion a route would, the records are again identical. Z3 gives a witness: route 12 with delays 3 and 3 against route 10 with delays 5 and 19/5.

## 7. What "fix" means

In section 2 the coefficient of the loop is one. Distance is half an echo count, so the carrier's speed is the unit and no number can appear. A unit is not a prediction.

The content is in pure numbers that the premises force to one:

|Number|Premise that forces it|Instrument|
|---|---|---|
|ρ for each kind of clock|Exchange symmetry|Two beams. Decay in flight|
|λ|Closure|Spin precession|
|Mass coefficient over clock coefficient|One carrier for energy and for signals|Capture γ rays against masses|
|Rod carrier speed over clock carrier speed|The rod is bound by the clock's carrier|Rotating resonators|
|Added fraction of source speed|Relay|γ rays from fast sources|

A material rod contributes one more number that the rule does not derive. For hydrogen it is the count of carrier ticks across a Bohr radius per Rydberg period, α/4π.
