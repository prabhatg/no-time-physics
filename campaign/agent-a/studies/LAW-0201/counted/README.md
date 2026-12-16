# Gravity measured by adding cells

**Proved algebra, certified finite exclusion of robust matching.** The counted mesh gives the required signs in 42/42 cases, against the [old wrong sign](../../LAW-0200/frame/README.md). Only 1/42 agrees in magnitude at 1%. A nonvanishing interface energy spoils the small-step limit of this particular sharp mesh. See [forecast](plan.md), [extension](limit.md), [Lean](Volume.lean), [exact matrix checks](check.cpp), [all results](all.csv) and [bound](limit.py).

## Construction

A site is one proper cube of side a=1/t, t in {1,2,4}. On a periodic cylinder of z layers take S=±1 in equal blocks, one or two cycles. Set n=m(m+1), h=½ log(1+1/m). For shear take transverse counts (m+1,m) on +, swapped on −. For conformal scale take (m+1,m+1) on +, (m,m) on −. In reference coordinates of transverse side a√n, the conformal layer thickness is a exp(−hS). Thus the proper cell density per coordinate volume is exp(3hS)/a³. The shear keeps unit Jacobian. Connectivity and cell size are prescribed. There is no dynamical remeshing yet.

[Graph](mesh.py) uses periodic unit transverse bonds. Between successive layers of sizes p,q put conductance √(pq) times the area of overlap of the two cells on a unit square. Shift control moves the larger subdivision by half a cell where axes differ. Gauge transport can live on each bond. Use the LAW-0200 nearest-neighbor complex matter action per component, trivial connection and mixing, J=b=1 in local units. At lapse N=1+εS the kinetic and mass terms carry N and each conductance carries mean endpoint N. Put K=I+t² Laplacian at ε=0. The energy and its lapse derivative are

    E = Tr √K,
    D = Tr S√K − Tr[K^(−1/2) diag((K−I)S)]/4.

Indeed the spatial matrix has derivative {S,K}/2−diag((K−I)S)/2. The kinetic normalization adds another {S,K}/2 under the root. S denotes either the sign vector or its diagonal. At fixed density ρ per element the extensive term is N Vρ with V proportional to the cube of the scale. [Lean](Volume.lean) checks the linear coefficient three, the 1:3 response and cancellation by −ρ in integer units. This holds for a constant per-site contribution. Exact finite periodic determinants have residual size dependence. [Arb control](volume.log) gives t, side and density relative to side 48 in lower 10⁻¹² ticks.

Write Δ for four interfaces minus two. The homogeneous terms cancel separately. Compare to the [static Einstein test](../../LAW-0200/frame/README.md), approximating the gradient by a jump over one step. The two extra jumps give 8anh² for integrated shear gradient squared and 8anh for the differentiated mixed gradient. With quadratic energy A/2 and mixed coefficient B this gives

    A=ΔE_shear/(4anh²),   B=ΔD_conformal/(8anh),   inverse G estimates 4πA and −4πB.

These finite differences are diagnostics at lattice-scale edges. A smooth derivative expansion is an extra hypothesis. At m=3, z=8, shifted t=2, 4πA lies in [11.595943,11.597007] and −4πB in [11.581150,11.581359]. B/A is in [−.998743,−.998632]. At z=12 it is already outside 1% and at z=24 lies in [−.985838,−.985665]. At m=5,z=12 the same shifted ratio is about −.402. The sole passing row also fails without the shift.

## Certification

[Trial](trial.py) rounds numerical proposals R,U for the root and inverse to 10⁻¹¹. A separate integer checker checks symmetry, diagonal dominance K≥I, R≥I/2 and both products with signed 128-bit intermediates (bounded by 2500·10²⁶·10⁶ plus 10³¹). A maximum entry residual times matrix dimension bounds Frobenius error of each product. Inverting the Sylvester operator R X+X√K gives ‖R−√K‖F ≤ ‖R²−K‖F. Multiplying by R⁻¹ bounds ‖U−K^(−1/2)‖F by twice the sum of this bound and ‖RU−I‖F. Both errors are below 10⁻⁶. Cauchy–Schwarz encloses the traces. [Bounds](allbounds.txt) give m,z,shift,mode (0 shear), cycles,t, observable (0 energy), endpoints. [Ratios](all.csv) and trace bounds use 10⁻⁶ ticks. The certificate checks the proposed matrices on regeneration. It needs no assumption of accurate floating eigensolutions.

## Why the ratio collapses

**Analytic reduction, certified constants.** Unshifted, z a multiple of four, m≥3. The shear interface W is doubly stochastic, hence contractive. Each axis has overlap lengths 1 through m twice in units of 1/n, by interlacing the two grids. Thus ‖W‖F²=(2m+1)²/9 and n−‖W‖F²≥n/2. This loss per area survives h→0.

Write K=dI−t²P, d=1+10t², P=4I+adjacency. Each horizontal block H=4I+adjacency_xy is positive semidefinite and identical up to permutation. Expand √(1−x)=1−Σ cⱼ xʲ with cⱼ>0, Σcⱼ=1. In Tr Pʲ each closed layer walk with p horizontal steps has nonnegative trace at most Tr Hᵖ by matrix Hölder with exponent p on those factors and operator norm on vertical transfers (bound n at p=0). This is the homogeneous value. For j<z/2 a closed walk spans less than z/4, so the deficit is additive per interface by translation and axis exchange. The second-order trace loss for the two extra interfaces is 4(n−‖W‖F²). Using c₂=1/8 and bounding the difference of the remaining nonnegative traces by nz·10ʲ gives

    ΔE ≥ n t⁴/(4d^(3/2)) − nz√d (10t²/d)^(z/2).

[Exact rational tests](limit.log) bound the tail by half the first term for z≥8192 and the three pitches, including the ratio for z→z+4.

For the conformal graph reconnect blocks by sign into two homogeneous tori of length z/2. With k interfaces remove k n conductance and add ≤k(m+1)². An edge Laplacian has trace norm twice its weight, hence ‖K−Kref‖₁≤6knt². The square roots differ by at most half this in trace norm, integrating exp(−s√K)(K−Kref)exp(−s√Kref) over s≥0. The diagonal term in D costs ≤knt² by summing both endpoint jumps. The reference D is identical in both profiles. Thus |ΔD|≤24nt². Since 2mh≤1,

    |B/A| ≤ 48 d^(3/2)/(m t²) → 0.

This argument concerns fixed pitch and widely separated abrupt steps. Smooth random meshes, different conductances and dynamical geometry remain open. The continuum arguments use the displayed trace inequalities. Lean and Z3 check finite implications and constants.
