# Two photons explicitly, all higher occupations bounded

**Certified finite comparisons under the same Hamiltonian and form reductions as [LAW-0196](../../LAW-0196/maxwell/README.md).** Both threshold and neutral energy use unrestricted photon occupation at fixed matter numbers.

| L | Raw S | Static replacement S ≥ | Static plus lattice charge S ≥ | Matched massive S ≥ |
|---:|---:|---:|---:|---:|
|384|1.10805–2.20852|1.12130|1.09650|1.07017|
|512|1.10480–2.17891|1.11487|1.09626|1.07046|
|768|1.10071–3.08552|1.10753|1.09512| |

B=T−E where T is the independent dressed threshold and E the neutral bottom. S=B₂/K with K=√(T₀²+4)−√((T₀−B₀)²+4). Raw speed spreads are below .22%. The two mass prescriptions match one-link work and the step force separately at each size using the earlier extra contact for μℓ=2. After both corrections the 10% question remains open. At 768 another .0001286 of moving deficit relief at fixed corrected rest gap is necessary just to reach 1%. No extrapolation is made.

[Protocol](plan.md) · [Later challenge](crossing.md) · [Inputs](inputs) · [Diagnostics](margins.log) · [Directed ticks](verified.txt) · [Scores](scores.csv) · [Lean](Pole.lean) · [Z3](guard.py) · [Replay](replay.sh)

## A sharper charged reference

Use the original cube with pitch π/4 and the [same w, Ω, signed B and Coulomb A](../../LAW-0196/maxwell/README.md). Indices are cyclic. A photon index denotes a full mode with axial component j, transverse polarizations already summed. Omit the common constant for verification. At fixed total index i use momentum cost c(j)=.706 min(dist(j),L/4)·8/L in motion and zero at rest, with b=.18·8/L or .20·8/L respectively. Set x_i=lb+c(i)−c(P/2). The list inequality in Lean accumulates subadditive costs with b per photon. Thus any partition costs at least 2lb at total P. Dark modes are free and pay at least c. The matching upper trial uses equal partition.

Complete squares between n and n+1 starting at **n=2**. As in [the prior proof](../../LAW-0196/maxwell/verification.md), this leaves

    M(p)=Σ_h g_h² J_h(p)²/(Ω_h−c(h)−b),   base(p)=w(p)−M(p).

At n≥3 the threshold follows from base(p)+2b>x_p. At two the diagonal reserve before eliminating the 1↔2 link is

    D=base(i−j−h)−x_i+Ω_j+Ω_h.

The [checker](charge.inc) starts completion at n=0 if vacuum and each one-photon block have budget, or at n=1 if the old Schur test works. For difficult rows split D by the positive weights d_h=Ω_h+w(i−h)−w(i), d_j likewise. The parent already holding photon j gets D d_h/(d_j+d_h). This choice follows recoil from the actual incoming momentum. The cost paid by that parent is bounded by

    Σ_h g_h² J_h(i−j)² / d_h · (d_j+d_h)/(d_j+d_h+R),
    R=base(i−j−h)−x_i+2w(i)−w(i−j)−w(i−h).

For two identical photons the two equal shares reproduce the squared bosonic factor two. Group by axial label and bins of d. Use the sum of maxima for R positive and minima otherwise. The checker validates positivity and extrema independently of logarithm rounding. Subtract this cost from the one-photon diagonal and finish the scalar Schur test. At 768 the old comparison gave a negative residual near −.000023 for the new line. The refined residual exceeds .00000028.

## Neutral floors

At rest recheck [the positive multiplier bound](large.inc) with the original costs. For the massive rest floor complete the zero oscillator exactly first. Attempts to raise the massless rest floors by .000014 to .000015 failed the multiplier check.

In motion use b=.15·8/L and check the signed Gram comparison H_R−M_R+c(P−R)≥x, x=2.8149, for every matter block R. The penalty includes interference. All n≥2 then support Y≤x+2b. To test a higher Y on vacuum eliminate the one-photon sector. For Ω−c<.14 bound the inverse by 1/(x+Ω−c−Y). Else use the inverse of the free diagonal shifted down by Σ A + 4 max M using the two-emitter square inequality. Sum the resulting signed Schur terms, preserving cross terms. [Moving verification](moving.inc) checks absolute row dominance after positive rescaling. Asking for x+.27·8/L failed at 384. Accepted floors before rounding are 2.81905 for 384 and 512, and 2.81770 for 768.

## Neutral ceiling with two photons

Use the same even vacuum trial u in 10⁻⁸ ticks, dropping the Nyquist coefficient, and the same one-photon vector χ_q=−g_q B_j u/(Ω_q+Δ_i), with Δ_i=w(i)+w(P−j−i)−top−Umin. Umin bounds the attractive kernel below. First treat −U as −Umin. Improve that bound by projecting U−Umin onto separations 0 through 20 in both directions and one normalized photon packet per j,

    f_q ∝ g_q/[Ω_q+w(P/2−j)+w(P/2)−top−Umin].

The projections commute. Write X_j=−⟨f_j,χ⟩, G_j=⟨f_j,g⟩, O_j=⟨f_j,Ω f_j⟩. For distinct axial labels j,k include a pair of these packets with amplitude

    [G_k B_k X_j + G_j B_j X_k]_i / [w(i)+w(P−j−k−i)+O_j+O_k−top−Umin].

Both time orderings contribute. Different unordered packet pairs are orthogonal even for the free energy form. The trial omits coincident labels and retains the union of windows of radius floor(L/64) around equal partition minus 0,j,k,j+k. Charge exchange makes the one-photon component odd and two-photon even. The [checker](trial.inc) counts reflected entries once with their exact multiplicity. At 768 the two-photon gain alone exceeds .0000356 per unit squared vacuum norm. Divide the negative trial residual by an upper bound on total norm squared before improving the ceiling.

The moving dressed trial is the readout at both momenta after translating the two charged indices by half the momentum. For energy floor l, trial ceiling h and cut D>h the spectral fraction is ≥(D−h)/(D−l). At rest cut at 90% of the minimum deficit, transfer by subtracting the worst state distance from the square root of the fraction. In motion use the midpoint of the minimum deficit and 1.01 times the maximum target. [Arb](score.py) checks raw inclusive weights above .36 and .023 respectively. The trial is extended. A unique pole or a local residue remains unproved.

## Corrections and verification

For static replacement subtract the origin shift [ticks](origins.txt) from [LAW-0196](../../LAW-0196/green/README.md) within one billionth. Add its positive shape allowance, bounded by half the axial quadratic. Recompute the vacuum moment by Fourier sums and charge all photon components the maximum. The [lattice line correction](../images/README.md) lowers each edge separately at order e². A common rest mass reset cancels from deficits. K uses T₀ restored into [2−threshold width,2]. This comparison retains the finite neutral dynamics. It gives no remainder estimate beyond the charged second-order term.

The [kernel](large.cpp) inherits the earlier directed binary64 bounds with contraction disabled and nearest rounding. Arb supplies mesh intervals. Positive resolvent reductions with fewer than 8192 terms carry 10⁻¹¹ relative slack. The charge allocation with at most 768×72 terms carries 10⁻¹⁰, exceeding 56800 accumulated unit roundoffs with normal operands. Grouping decisions are checked on actual intervals. The operator reductions are analytic assumptions. Each verified case reports controls, then two neutral floors and four edge endpoints, then the rest and moving trial estimates, all outward in trillionths after the case label. Only upper trial endpoints bound energies. Scores are in 10⁻⁷ units.
