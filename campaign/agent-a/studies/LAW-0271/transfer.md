# An energy bound from the infrared population

**The minimal two-reaction interpretation requires repeated transfer of energy between the fields.** Even though the radial energy fraction rises by only .0308, gross exchange must exceed the entire energy of the system in each direction on the primary 640–4800 comparison. This is conditional on the continuum kinetic assignment. It is not a violation of energy conservation.

[Arb records](cut.log) · [Calculation](cut.py) · [Lean](Traffic.lean) · [Z3](tests.log) · [Independent inverse and pair calculation](inverse/README.md)

Let j and y be the drops in m n/ρ for radial and angular particles, respectively. As in the kinetic handoff, assign the angular zero-bin energy to a resting massive bin. Compare at fixed density, neglecting minute expansion. The parent gravitational lower bound used a more conservative convention that omitted zero momentum. Keep the tests distinct.

For σ↔aa let D and I be gross forward and inverse event counts in m/ρ units per volume. For σσ↔aa use P and B. Then

    F=D−I, G=P−B, j=F+2G, y=−2F−2G,
    F=−j−y, 2G=2j+y.

An isolated first channel conserves W=2J+Y. The mapped W falls by 12.28%. The two-channel fit requires F=−.16021 and G=.10981. The pair vertex is present in the common action. These two parameters automatically match two net changes.

## A third observable

Measure the increase S of the angular count below q in units of m. For 0<q≤3/8, at most one outgoing massless particle can be this soft in either forward event. For soft momentum p, the partner energy k must obey 4pk≥1 in a decay or 4pk≥4 in a pair conversion by the invariant mass and opening angle. Thus a soft-producing decay costs at least c=q+1/(4q), since p+1/(4p) decreases up to 1/2. A pair costs at least q+1/q≥2+c. A pair with no soft product still costs at least two. Integrating these positive costs, even allowing absorption of soft quanta, gives

    D+B ≥ S−G,     E_forward ≥ 2G+c S,
    E_inverse = E_forward + ΔE_radial.

Energy is in units of total energy. The last equality assumes only the two processes exchange energy between sectors. Lean proves the per-event price at q=.20, composition, weighted conservation and the aggregate implication. Z3 checks the variable cut and possible escapes. The invariant-mass statement and aggregation into gross currents use on-shell kinematics.

| Fine 640→4800 cut | Soft increase | Min. forward energy | Min. inverse energy |
|---|---:|---:|---:|
| .20 | .65050 | 1.16286 | 1.19364 |
| .25 | .65050 | 1.03276 | 1.06354 |
| .30 | .33684 | .60139 | .63217 |
| .375 | .11020 | .33442 | .36521 |

At .20 at least .54069 in D+B must run against the fitted net directions. The .20 and .25 cuts select the same lowest shell. This was an exploratory choice. On a fresh 40³, mL=32, seed 269 comparison up to the accepted mt=3520 the .20 bound still gives 1.09263 forward. Its 4800 sample has UV fraction .0638. The larger mL=40 control is UV-limited at 960 and gives only .03885 forward there. A volume-independent claim would be premature.

Elastic angular redistribution can populate the soft bin without making any new angular pair. Another escape is failure of continuum kinematics or the assignment of sharply on-shell particles to correlated waves. The abrupt cut is especially sensitive to the first lattice frequency. A useful discriminant would measure the conditional hard partner of a new soft wave. For p=.20 the required hard companion is at least 1.25 for decay and 5 for a pair. A net drift toward long wavelengths with no such partner need not be chemical production.
