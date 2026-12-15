# Raising the scalar cap increases the excess

**Certified, finite systems.** The fixed rule in [plan.md](plan.md) rejects the proposed repair by raising the cap through seven. At W=8, h=1 and P=2 the localized X≤3 reading near 1.400 is already high. Both X≤5 and X≤7 move farther above 1 in the same L=48,64 boxes. At h=1/2 the periodic-reference comparison shifts upward as well. The direction of the last increment alone is unresolved for L≥32. Neither the unbounded Fock space nor a continuum limit is certified.

[Raw intervals](levels.csv) · [Charge lines](lines.csv) · [Sharper pair endpoints](tight.csv) · [Scores](scores.csv) · [Z3 trends](trends.csv) · [Lean algebra](Tail.lean)

| L | h | S3 | S5 | S7 |
|---:|---:|---:|---:|---:|
|16|1|1.37790…|1.48663…|1.49481…|
|16|1/2|1.11909…|1.1295 approximately|1.12954…|
|32|1|1.39995 approximately|[1.467,1.546]|[1.450,1.598]|
|40|1|1.40011…|[1.467,1.547]|[1.450,1.598]|
|48|1|1.40016…|[1.447,1.845]|[1.447,2.118]|
|64|1|1.40020…|[1.447,1.845]|[1.447,2.118]|
|48|1/2|1.19575…|[1.197,1.219]|[1.197,1.220]|
|64|1/2|1.19819 approximately|[1.199,1.222]|[1.199,1.222]|

**Certified.** The 1% moving-gap, four-speed and derived clock-ratio gates each fail in all 36 cases. The clock ratio compares the inferred gap dilation with √2. It uses the same energies and adds no independent clock evidence. The frozen geometric continuation is applicable only at L=8,16. At L=16 it yields roughly 1.49548 and 1.12954 for h=1 and 1/2 respectively, conditional on the geometric rule. Z3 certifies interval directions and checks the contraction condition. A blank continuation means the intervals do not establish contraction.

## What was varied

Retain the LAW-0195 weight-2 scalar waveguide, two internal labels g,e, fixed charge number, both emission orderings and no added contact. All momenta are ring indices modulo L, in units 8/L. The oscillator and both charges use the same rounded face dispersion w. A charge with label s has diagonal w+d_s. Emission at incoming momentum i flips s, leaves momentum i−q and has magnitude

\[
 h b_i b_{i-q}\sqrt{(n_q+1)/L},\qquad b_i=\lfloor10^5/\sqrt{w_i}\rfloor/10^5.
\]

The reverse is its transpose. Choose the sign negative by oscillator parity. X counts photons plus e labels. The pair and odd single retain odd X through C=3,5,7. The even single retains even X through C−1. The threshold T(P) is the minimum over **every** momentum split of the two independently dressed singles. The stricter shared-cloud resource gate and all previous failures remain open or failed as before. This experiment concerns the private-cloud diagnostic.

With rest mass M and moving pair energy E₂ the raw ratio is

\[
 (T(2)-E_2)/(\sqrt8-\sqrt{4+M^2}).
\]

For κℓ<10, use the moving gap of the matched periodic contact as the denominator instead. Here κ=√(1−M²/4) and ℓ=2πL/8. L=32 crosses the switch at strong coupling. Its all-periodic comparison agrees on the direction. Time and length are background inputs through the Hamiltonian and box spacing. A fundamental metric remains allowed.

## Why the large boxes are bounds for the requested caps

**Proved in Lean.** After clearing denominators, the weighted edge inequality and its finite sum follow from a square. **Certified by integer arithmetic.** The verifier applies this bound to the following finite Hamiltonian. For a sector with m=1 or 2 charges and n photons above the explicitly solved part, let δₙ bound the loss on that layer from all higher layers. Start with zero at the actual cap. At a trial energy at most U put

\[
 g_n=n+m(1+d_{\min})-U-\delta_n>0.
\]

For each possible backward absorption by charge a of one of the n photon occurrences q, allocate the child diagonal credit

\[
 D_{aq}/(mn),\quad D_{aq}=g_n+n(w_q-1)+w_{p_a}-1 .
\]

Summing the photon terms recovers their full kinetic excess. The charge terms consume at most the total charge excess. Missing edges only reduce the allocation. With r equal photons of a given mode, group the r credits and use the weighted edge inequality against the physical matrix element proportional to √r. The occupation cancels. Thus the next sufficient loss is

\[
 \delta_{n-1}=\frac{mn h^2 A}{L}
 \max_i\sum_q\frac{b_i^2 b_{i-q}^2}{g_n+n(w_q-1)+w_{i-q}-1}.
\]

A=m except at the highest pair layer n=C where only gg is allowed, so only the excited member of the mixed parent can emit and A=1. This recursion accounts for the whole omitted space including multiplicities. The lowest level of the retained block shifted **down** by the last loss on its top layer gives a lower bound when that bound is ≤U. The unshifted compression gives the upper bound by the variational principle. All signs, energy cutoffs and positive denominators are checked. The proposal uses upward integer divisions. The independent checker repeats the sums with ten additional guard decimals per term.

L=8,16 and all C=3 cases enumerate the full requested caps. Otherwise keep three photons explicitly for singles and three or four for pairs, including both odd-layer label choices where allowed. At h=1 and L=48,64, a second four-photon enclosure sharpens precisely the two endpoints needed for a lower score. For any common bare shifts, the seven-cap rest bottom bounds the five-cap bottom from below by inclusion. The four-photon compression is contained in both caps, so its moving upper bound also serves both. The common bare-shift box below justifies this transfer despite separate calibrations. The broad upper scores are deliberate.

## Calibration and certificate checks

For enumerated boxes the rounded d values reproduce each single rest energy within 101 ticks of 10⁻¹⁰. For the bounded runs, the verifier brackets **exact** rest calibration inside a common square. Each rest eigenvalue is continuous and coordinatewise nondecreasing in the two bare shifts. For its own shift high and the other low the certified lower bound exceeds 1. At the opposite corner the upper bound is below 1. Monotonicity extends the inequalities over opposite faces, so the two-variable intermediate value theorem gives a simultaneous solution. Any solution in this square changes a single energy from the center by at most its radius, and a pair energy by at most twice that, by diagonal comparison. Uniqueness is unnecessary.

The floating solver is solely a witness generator. The independent verifier enumerates sorted occupations with combinatorial ranks and reconstructs each row. It rescales amplitudes by √(Lⁿ∏n_q!), so removal terms repeat by occupancy and addition terms carry 1/L. The mixed pair array uses the excited momentum, lifting by charge exchange to both labeled configurations. Same-label arrays retain every first momentum. For every positive integer witness v it checks the two componentwise inequalities (e−ε)v ≤ Hv ≤ (e+ε)v, sufficient by the nonpositive off-diagonal signs. With amplitudes below 1.1×10²⁴ after scaling, L≤64, 1/h≤2, w≤5 and n≤7, both cleared sides fit signed 128-bit arithmetic. A preliminary 24-sweep sharp-endpoint proposal failed the residual test. The accepted run uses 29 sweeps and a checked 0.0002 endpoint tolerance. The main tolerance is 10⁻⁸.

Run `bash replay.sh` with g++, Python, NumPy, SciPy, python-flint, z3-solver and Lean 4.19. The vendored grid.py, trig.py and periodic.py are LAW-0195 legs/grid.py, legs/trig.py and volume/score.py. Witnesses stream through pipes. The largest exact check uses substantial RAM, so run serially. All builds are temporary.
