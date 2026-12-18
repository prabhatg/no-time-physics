# A neutral clock and a flux ruler on the Dirac walk

**Independent measurement audit.** Two directed Ramsey records recover 96 elapsed walk layers without prior knowledge of the coin. A separate calibrated twist resolves 16 sites per side. A rival with 488 elapsed layers passes all three endpoint phase tests when the detector loses winding counts. The absolute unit is still free.

[Design](design.md) · [Alias challenge](extra.md) · [Exploratory detector budget](precision.md) · [Lean](Ramsey.lean) · [Axioms](Ramsey.log) · [Arb, Z3 and matrix check](read.py) · [Results](read.log)

## What is being measured?

Use the unperturbed [walk](../plan.md) and its filled negative principal bands on a periodic cube with J sites per edge, J divisible by four. For momentum (k,0,0) the two mode phases are ±E(k), with cos E=cos θ cos k and 0<θ<π/2. A positive particle at k and hole in the negative branch at k′ has phase cost E(k)+E(k′) relative to the filled state, modulo 2π. Choose one polarization. All superposed configurations have identical total fermion number. An external pulse supplies excitation energy and any momentum difference. The apparatus and control are independent resources.

Prepare (|A⟩+|B⟩)/√2 in each of three separately tagged experiments. Measuring both quadratures of the coherence between A and B gives cos and sin of the accumulated phase, up to a calibrated sign. Equivalently use two final Ramsey pulses with relative analyzer phases 0 and π/2, followed by occupation readout on separate copies. The two branches in each experiment differ by moving one fermion. These are number-conserving bilinears. The polarizations, charge, eigenmode selection, spinor controls and momentum references must be supplied or characterized independently. The calculation assumes an external U(1) connection. It does not build an interacting gauge-invariant detector or charge dressing.

| Record | Branch A | Branch B | Directed turns after K layers |
|---|---|---|---|
| H | Sea | Particle and hole both at zero | Kθ/π |
| B | Particle and hole both at zero | Particle at π/2 with the same zero-momentum hole | K(π/2−θ)/(2π) |
| F | Twisted sea | Twisted particle and hole both on the continuously tagged zero canonical mode | K arccos[cos θ cos(Φ/J)]/π |

The quarter-zone mode is selected by a repeating four-site pattern. This costs a local spatial reference and an assigned axis. For F apply a total twist Φ=π/2 through the x cycle, or a constant phase Φ/J on each x link in uniform gauge. The experimenter need not know J to twist a boundary seam. Track the untwisted zero label under continuous insertion and prepare the selected state in the final, static field before the gate. A uniform time-dependent connection preserves canonical labels. A seam protocol must implement equivalent state transport, including any required temporal links. The idealized reader obtains no work or time credit for this preparation. A gauge transformation must transport the state and the controls together. The free data are insensitive to a simultaneous reciprocal shift by π along two axes, so identifying mode labels by energy alone would be insufficient.

## Separate recovery of duration and length

The hidden target has θ=arcsin(3/5), K=96 and J=16. The three ideal records are 19.663945411, 14.168027294 and 19.859305983 turns. Only the start, stop and accumulated directed turns are supplied for inference. The gate's generation is external. Assume a per-line error ≤.001 turns, no missed cycles and known principal branches. Since two predictions compatible with the same data could differ by .002 turns per line, propagate that doubled bound.

**Time.** The cancellation K=2H+4B follows from E(π/2)=π/2. The resulting bound |ΔK|≤.012 leaves exactly one integer. Then θ=πH/K is in [.6434356,.6435666]. This inference uses band structure on the assumed graph and common gate. Preparing an unknown-energy eigenmode is an idealization, so a more complete account would include how the tags are selected and how much information is already in the control apparatus.

**Length.** H and B are unchanged by doubling J. With calibrated twist and the specified label,

    J = Φ / arccos[cos(πF/K)/cos θ].

The inverse uses 0<Φ/J<π. Arb gives 15.8388<J<16.1662. Doubling the size reduces F by .14633546 turns. A zero twist gives F=H and loses the ruler entirely. For a rectangular torus this measurement constrains the x cycle only.

In units with ℏ=c=1 let M=θ/ℓ denote the rest quasienergy expressed as mass. Then MT=Kθ lies in [61.7698,61.7824] and ML=Jθ in [10.2949,10.2971]. Here T=Kℓ and L=Jℓ use the common supplied conversion of step and edge. The change ℓ→rℓ, M→M/r preserves every reading. Even an imposed relation G=Cℓ² would leave dimensionless observations unchanged under G→r²G. A separately calibrated dimensionful G and a unique positive C would set the unit in that calibration. The paired-sea walk supplies no such C. A fundamental metric with the same records remains allowed.

## What the apparatus can conceal

* With K′=100 and θ′=96θ/100, H is fixed and B increases by exactly one turn. Wrapped H and B coincide. F moves by .0193398 turns. A stronger rival at K′=488, θ′=.126590382 and J=16 changes B by 98 turns and F by 5.000075393 turns. This fits all endpoint phases within the stated tolerance. Numerical matrix eigenvalues independently check the phase formulas at the target and this rival.
* With unwrapped temporal phase but uncertain twist, J=32 and Φ=π reproduce F exactly. Even knowing only the final Wilson phase exp(iΦ) leaves an ambiguity. The history J=80, Φ′=5π/2 has the same holonomy and the same ratio Φ′/J′. An extra controlled twist π/2 on the same tagged branches separates them by .489323 turns. The ambiguity concerns physical size and state preparation, not a change of gauge alone.
* Visibility, opposite signs, branch choices and turn losses must be monitored. To illustrate their cost, grant separate preparations at each of 96 layer marks and unit visibility. For binary ±1 quadratures, Hoeffding bounds the probability of either quadrature drifting by more than .004 anywhere across three records by 12K exp(−N·.004²/2). With N=1.5 million repeated shots per setting this is below .00708, conditional on the assumptions. The vector error gives phase error below .001 turns and all target increments stay below half a turn with margin. This sufficient example spends 864 million shots and **supplies layer access**, which itself can reveal K. It does not demonstrate autonomous winding memory. No quantitative success rate follows for a single unmonitored gate.

Lean verifies the cancellation, tolerance algebra, winding rival, twist uniqueness with its angle supplied, extra-control identity and scale invariance. Z3 checks three algebraic exclusions and two rivals. Arb supplies the stated interval comparisons, including the search witness. The pulse model and trigonometric inversion are analytical. Run bash replay.sh in the parent environment, or add --skip-lean to omit compilation.
