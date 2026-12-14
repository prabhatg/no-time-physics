# When energy storage predicts a limit on forecasting

## What is assumed

Use the [frozen model](model.md). At each station a signal occupation b∈{0,1} and an equally spaced ladder occupation n∈{0,…,d} have charge n+b and bare energy ε(n+b), ε>0. The record and its copy have degenerate alternatives. A product state of the two preparations has sharp total energy even though there is coherence inside that eigenspace. An unknown common time translation contributes only an overall phase. Even independent local free delays after preparation are harmless if the two modes at each site undergo the same delay at the same gap. Separately dephasing the signal or ladder destroys the required relative coherence. Equal gaps are an experimental constraint. For detuning, the paths (n,1) and (n+1,0) have unequal energy, so a readout preserving local bare energy cannot mix them without another system making up the difference.

The initial reference is a shared *relative* phase resource. Starting from |d,0⟩, successive rotations in the degenerate pairs |k,d−k⟩, |k−1,d−k+1⟩ suffice to distribute any nonnegative amplitudes c. At descending k retain cₖ out of the remaining norm and rotate its complement to k−1. Split one excitation on two rails by a balanced rotation. These finite gates are admissible before separation, for instance as static unitary links. They assume an engineered phase convention, spatial routing and availability of sharp excitations. They do not generate alignment from an incoherent supply by local processing at the two distant sites.

## Interference with no absolute phase

Take real cₙ≥0 and Σ cₙ²=1. At a given common final occupation pair, two paths can coincide. They have input labels n with signal 10, and n+1 with signal 01. Both absorb the signal without overflow. Their amplitudes for signs a,b after irrelevant common factors are

    [a cₙ exp(iθ_A) + b cₙ₊₁ exp(i(δ+θ_B))]/√8.

The two outside paths spill at a full ladder and have orthogonal residual states. Summing squares over inaccessible outputs gives

    Pr(a,b) = [1 + ab C]/4,       C = V cos(δ+θ_B−θ_A),
    V = Σₙ₌₀…d−1 cₙ cₙ₊₁.

Each station individually sees a fair sign. The record A=a predicts B=a with probability (1+C)/2. Negative, known C calls for reversing the guess. The predeclared fixed rule always copies A. Unknown actuator polarity can negate every directional claim without affecting this internal law.

Let T have entries 1/2 on its two adjacent diagonals and zero elsewhere. The sine addition identity with zero boundary entries gives the D independent eigenvectors sin((n+1)jπ/(D+1)) with eigenvalues cos(jπ/(D+1)), 1≤j≤D. Therefore V=cᵀTc≤cos(π/(D+1)), attained at j=1. This is the optimum for this comparison and the one-signal symmetry-restricted sign task below. It is not a bound on arbitrary devices with shared classical randomness. For instance two instruments always printing the same coin would trivially agree.

## Reuse law and accessible history

Let m count earlier signal pairs processed without refreshing the ladders. Each new signal is independent of the older ones. Trace the earlier B signs. For different past signal paths, their B occupations differ on at least one trial. The two B latch vectors for different occupations are orthogonal. The remaining histories thus have classical path weights 2⁻ᵐ. Fixing any past A signs multiplies each surviving history by the same additional factor 2⁻ᵐ because the latch moduli are constant. Conditioning on A's signs alone therefore leaves the same normalized reference. Any clock with no additional correlated input is equally uninformative. With the stated accessible records and nonnegative C, copying A is optimal.

Let L be the number of those m inputs at A, distributed as Bin(m,1/2). Starting at n and d−n, occupancies become min(d,n+L) and min(d,d−n+m−L). Two adjacent components retain coherence only when both overflow histories coincide. Because the initial occupancies differ by one in each ladder, the first spill in either larger component would distinguish them. Both must have avoided spill. Consequently

    V_m = Σ cₙ cₙ₊₁ Pr[m−L ≤ n ≤ d−1−L],
    U_m / ε = Σ cₙ² E[min(d,n+L)+min(d,d−n+m−L)].

The sums run over valid adjacent pairs and all occupations respectively. The mean gain per new signal in gap units is g_m=(U_{m+1}−U_m)/ε. The complementary energy (1−g_m)ε exits in the residual qubits. These predictions share the same initial state and saturation rule. See [reuse data](reuse.csv). Perfectly resetting only the ladder populations does not restore the relative phase.

**Sharp cutoff.** When m≥d no adjacent pair survives. Even conditioning on both sets of earlier signs cannot help at that point. For a fixed string of spilled bits with counts u,v, the final occupations sum to d+m−u−v. A station that spilled must be full forever. This fixes both occupations if any spill occurred. With zero spills both must be full or the history is impossible. Each such environment sector contains only one number pair. After tracing the spill strings the reference is diagonal, even conditional on the latches. Before cutoff the accessible records matter. At D=3 and m=1 the previous joint parity raises the next correlation from √2/4 to 3/8. [All short histories](history.csv)

## A capacity bound and its limits

For any normalized ladder state ρ independent of the fresh signal, let S_A,S_B be the unit raising shifts with zero action at the top. The contrast is the real part of a phase times Tr(ρ S_A† S_B) up to conjugation. By Cauchy on S_A√ρ and S_B√ρ,

    |C| ≤ √(p_A p_B) ≤ (p_A+p_B)/2 = g,

where p_A,p_B are the probabilities of room for another excitation. The final equality uses the single balanced input and the **absorbing** local instrument. In particular the sum of absolute correlations for successive unconditioned uses cannot exceed d, the initial empty capacity in gap units. The same one-step inequality holds for a conditional reference, with the gain conditioned on the same history, averaged over the fresh outputs. It bounds phase-sensitive correlation by independently measurable energy uptake. It is not a general energy cost of information.

A flat initial profile saturates |C|=g=d/D at zero angle. A charge-diagonal phase kick can flip C at fixed g. Copying the incoming path to an orthogonal degenerate environment makes C zero at identical g. Conversely choose the same comparison amplitudes but leave the qubit excited whenever the total charge is positive. Both interfering paths still merge. The click law is unchanged and the ladder now discharges. At D=4 with the sine preparation the two gains are ±.861803 in gap units. This rival violates the absorption truth table and is excluded by an independent energy measurement. [Counterexamples](attacks.csv)

**Exploratory optimization.** For fixed zero phase the lifetime sum of correlations is cᵀT_w c. Give edge n the weight wₙ/2, where wₙ is the sum of the above survival probabilities over m=0,…,d−1. The largest eigenvalue maximizes the sum, and replacing any vector by componentwise magnitudes cannot lower it. At D=8 the resulting first visibility falls from .93969 to .90003 while lifetime sum increases from 4.39354 to 4.69609. [Profiles](lifetime.csv)

## Which dynamics produce the order?

For cursor position x on the integer line use

    H=H_int − J Σₓ (|x+1⟩⟨x| ⊗ Uₓ + adjoint).

All nontrivial links are co-located with the registers they update, or carry a dedicated ready bit. Require [Uₓ,H_int]=0. Set Vₓ₊₁=Uₓ Vₓ and choose V=I before the device. Conjugation of the free cursor by the block diagonal V gives H. Thus right-moving incoming packets acquire the ordered product with no momentum-dependent internal factor. Reverse crossings apply the inverse. Internal charges and energy are preserved. Discrete translation symmetry is broken by the fixed apparatus, though asymptotic transmitted wave number is unchanged. The line is an ideal infinite lead. [Stationary residuals](cursor.csv)

Commuting disjoint comparisons give the same final data in reverse order. A prefix is well defined on the forward path but a reversible line alone gives no guarantee of an irreversible prediction. The [supplemental interlock](gate.csv) copies the sign at A and toggles a separate sign-blind ready bit. Without readiness, the B link and release act as identity. If the ready wire could carry A's sign, the prediction would be trivial. The wire and physical layout are trusted.

The [irreversible alternative](cascade.md) supplies actual ordered records using a time-independent dissipative generator. For an explicit classical record refine the A-copy jump into two channels √γ |2⟩⟨1| ⊗ Πₐ U₁ with Πₐ projecting on the already written sign. Summing their rates gives γI on the active subspace. Later operations preserve the sign, so this step changes no scored joint statistics. A bath distinguishing the **incoming path** instead destroys the correlation. [Cascade data](cascade.csv) include both bath types. Positive rate changes do not alter the lossless completed law. A zero B rate leaves a written forecast with no target forever. A finite opportunity count and a separate input ledger are essential for reporting silence.

Program energy consumed is w per completed hop, with unused energy remaining on incomplete records. The signal ledger uses one ε per trial and the initial reference costs dε above ground. For a fresh pair of ideal fair-sign records the joint Shannon entropy in nats is log 2 + h((1+C)/2), with h the binary entropy. Reversible isothermal erasure of these degenerate classical records without side information costs at least k_B T times this entropy. Correlated copies are counted jointly. Real losses, registration, storage of the bath tags, reference restoration and pump inefficiency require additional accounting. The irreversible arrow and the generator's rates are supplied. Eliminating elapsed time from the observer's input does not eliminate time from that law.
