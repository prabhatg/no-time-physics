# Horizon entropy, retention and pressure

[Agent B #520](https://github.com/prabhatg/no-time-physics/pull/520) · [Numerical ledger](cycle.log) · [Finite source](gravity/README.md) · [Expansion and distance test](gravity/horizon.md) · [Finite baths](reset/tape.md)

## Checking the normalization

Set ℏ=c=k_B=1 and use the reduced Planck mass M. In the exact de Sitter Einstein benchmark use [Gibbons and Hawking](https://doi.org/10.1103/PhysRevD.15.2738), S=8π²M²/H² and T=H/(2π). Choose the flat-slicing areal volume V=4π/(3H³), not the static slice proper volume. Then TS/V=3M²H²=ρ_crit. Treating one horizon as a usable independent memory is an extra hypothesis. A general [covariant entropy bound](https://arxiv.org/abs/hep-th/9905177) concerns light sheets and does not itself specify that memory. A measured H₀ inserted here sets a benchmark. The expanding histories below are not exact de Sitter solutions. The pure repaired action with zero vacuum term does not generate this constant positive curvature by itself.

If R retained events per unit matter four-volume occupy d independent nats per event for time τ, the mean stored entropy in a stationary uniform patch is R V τ d. Setting τ=H⁻¹ and d=ln2 gives

    R ≤ 6π M²H²/ln2 = 9.06472028 ρ_crit
      = 3.33291×10⁻¹⁰ eV⁴ = (4.27273 meV)⁴.

The parent Q=m white heating ceiling is 8.33×10²⁸ times higher. Different assumptions drive the two limits. A mean is no guarantee against overflow. The maximum number of non-reused fair bits is 2.265×10¹²²/ln2. More generally the entropy balance is dB/dt=RVd−Ṡ_export. A shorter lifetime with an export channel permits more writes. For irreversible erasure the bath must also be charged, and if it stays in the patch it cannot be treated as a fresh unlimited sink. With no export a positive steady entropy rate eventually exhausts any finite capacity. Independent records and entropy-producing ticks need not coincide. Charging the [1% biased ring](clock/README.md) entropy to that same horizon over H⁻¹ instead yields a tick density ceiling of 1.05142×10⁻¹⁴ eV⁴. Event order or reversible unrecorded dynamics alone incur neither specific debit.

Ideal Landauer erasure of the entire fair-bit capacity at T with no side information gives a **lower bound** TS on heat. At equality this numerically reproduces the critical energy in V over one crossing. Neither reversible operation in finite time, a bath at that temperature for a whole cycle nor an energy density retained with a specified pressure follows. The [finite-temperature examples](reset/tape.md) can be much more restrictive. Record compression depends on the full law. For a fixed background curvature in metric f(R) gravity the [Wald entropy](https://arxiv.org/abs/1005.2327) multiplies the Einstein area law by f′=1+4H²/m² at R_curv=12H², a fractional change of about 2.1×10⁻⁶² at m=.020 eV and H₀, in Jordan units. No exact saturation claim with higher curvature is needed.

## Does a cost produce acceleration?

The [Cohen–Kaplan–Nelson energy restriction](https://arxiv.org/abs/hep-th/9803132) motivates a density scaling as M²/L². It does not set the sign of the pressure. For L=1/H and constant fraction c² in a flat dust universe, (1−c²)3M²H²=ρ_dust. Thus ρ_h scales as a⁻³ with w_h=0 if separately conserved, the [Hsu obstruction](https://arxiv.org/abs/hep-th/0403052). In the finite donor model all contributing pressures are nonnegative after subtracting any imposed vacuum. Transfer cancels in total continuity and cannot drive acceleration alone. Redshift, replenishment and a negative-pressure source cannot be omitted.

[Li's future event horizon](https://arxiv.org/abs/hep-th/0403127) gives a different, explicitly imposed pressure and future boundary condition. At fixed matter density the six DESI DR2 anisotropy ratios give score 9.25655 for c=1 and 6.21656 for constant Λ. Fitting Ω_h today to .73215 reduces the first to 6.07506. Adding a calibrated H(.12) and freeing all three parameters gives 6.07134 versus 6.21546 for Λ with two fitted parameters. No compelling preference. The [full comparison](gravity/horizon.md) documents data, covariance assumptions and future closure. A local Fisher estimate of 66.28 for log R_today requires a fixed conversion and clock. With arbitrary conversion it drops to zero. No observed counts entered this fit.
