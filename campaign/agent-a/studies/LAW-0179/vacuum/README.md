# Which generator reaches a thermometer or gravity?

Extension after [B #392](https://github.com/prabhatg/no-time-physics/pull/392), items 4, 5 and 9. [Design](protocol.md) · [sums](ledger.py) · [all sizes](ledger.log) · [128³ boundary comparison](plane.log). The prior pulse values were known. The new spectrum uses the parent [modal reduction](../modal.py), cross-checked by direct twelve-coordinate matrices on 8³. The new planar calculation reuses the [boundary audit](../heat/README.md). These are synthetic consistency checks.

## Recompute all three old answers in one unit

For LAW-0178 put $t=\sum_i\sin^2(k_i/2)/4$, $\Omega=\sqrt{t(1-t)}$ and $\omega=2\arcsin\sqrt{t}$. Define multipliers $f=1$, $1+t(t-27/56)$, and $\omega/(2\Omega)$, respectively. The last is the branch of the one-mode logarithm continuous from zero with no added turns, expressed in H units. In return units its frequency is ω. Write $d=4\sum_{i=y,z}\sin^2(k_i/2)$ for a yz square. Then
$$
 \Delta E_1=\langle f d (1-\cos\omega)\rangle,\qquad
 E_{vac}/L^3=\langle f\Omega\rangle .
$$
Angle brackets average the Brillouin grid. The zero-point sum includes both transverse modes with the usual half per oscillator and zero harmonic contribution. At L=128 the results are

| Old conserved quadratic | Pulse and reversal | Vacuum per primal cell |
|---|---:|---:|
| H | 3.500000 | .455013084 |
| Weighted H | 3.559431 | .448242182 |
| Return generator in H units | 5.561509 | .650255034 |

Multiply the generator row by two for energy in inverse-return units. For instance the vacuum then gives 1.300510068. All three have the same ground covariance since the oscillator energy in each block changes by a positive multiplier. The old selected subsystem still has 472.44652 nats and contact weight −18.78022. Replacing H by its logarithmic rival cannot fix that contact. A discrete-time map alone would allow other logarithms and undetermined additive constants.

## Re-evaluate with the charged rings

The new continuous Hamiltonian generates evolution and sets the work ledger. In a Gibbs test at inverse temperature β the density is proportional to $\exp(-\beta H_{ring})$ on the physical oscillators. Each vacuum covariance block is multiplied by $\coth(\beta\omega/2)$ for its true mode energy ω. Probe detailed balance would compare upward to downward rates at that energy. A clock, bath coupling, weak-probe limit and thermal preparation are extra assumptions. An isolated quadratic system does not ensure thermalization. The heat-kernel parameter $s_0$ in the contact test is a regulator, unrelated to β. The selected boundary entropy is a reduced vacuum entropy.

For J=1 the new oscillator vacuum sum per cell is
$$
 \frac12\left\langle \sum_{a=1}^6 \omega_a(k)+6\right\rangle+12(N-1).
$$
The symmetric six-branch calculation has one zero at nonzero momentum and three at zero. Three spectator modes of frequency 2 per momentum add 6 inside the half. Each orthogonal copy difference supplies three faces with energies 2,2,4 apiece. The result at L=128 is **9.642028858 + 12(N−1)** in J units. It differs by less than .00000005 from the size-64 value at the same N. These are per-generator tangent oscillators in the stated convention. They exclude classical background energies, microscopic ordering corrections, counterterms and material support. Comparing to the old generator requires a time convention. With one return identified with $1/J$, the old equivalent is 1.300510068 J per site. Absolute vacuum phases remain unmeasured.

At N=1 the new ground state gives **495.41392 nats** for the same 4,096 selected plaquette pairs after normalizing the commutators. The normal displacement gives $D_0=.99199730$, $D(2s_0)=.98412251$, $C=-2.15983046$ and **W=−23.91797**. The second reading misses .5. The density obstruction in the boundary audit survives any positive spectrum with at most one channel per primal area.

## What actually gravitates?

**Conditional choice.** Couple a uniform lapse u to the complete Hamiltonian as $H(u)=u(H_{ring}+H_{battery}+H_{support})$. Its derivative at unity selects the true generator, so a fully closed exchange cannot change the uniform total. The analogous rule in the old model selects the third row in return units. A local stress source requires variation with respect to spatial geometry and a conserved energy flux including recoil. Neither is supplied by the contact prescription. For example adding $(u-1)X$ for a conserved gauge-invariant X leaves all flat evolution at u=1 intact and alters the inferred source. A clock redshift or independent stress measurement is required. Consequently the ground-state contact comparison uses the generator vacuum but does not establish which energy sources gravity.

**Regional test.** With fixed J, N and regulator, an extensive offset may be absorbed once into a homogeneous vacuum density. For fixed N the thermodynamic old oscillator sum is common to equal regions at fixed parameters, independent of a matched overall rescaling of inertia and stiffness. A speed or cutoff change need not preserve it. A new count jump by one shifts the ring oscillator term by 12J per site at fixed J before any background compensation. One common subtraction cannot erase two unequal densities. In a covariant interpretation with fixed gravitational coupling, the divergence of a varying vacuum term proportional to the metric is proportional to its gradient. Balancing stress or energy exchange is needed at the wall. A global integration constant can coexist with such a variable source. Neither oscillator sum alone fixes a cosmological constant.

Run bash replay.sh from this directory with the parent and heat folders intact. All grid integrations are floating-point calculations. The 128³ entropy and contact check can take about a minute.
