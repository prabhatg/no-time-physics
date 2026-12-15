# One work calibration and a mobile dipole

**Certified within the finite waveguide model.** All sixteen positive gaps at P/M=2 miss the relativistic prediction. Eight nevertheless pass the three-speed gate. Nuclear, atomic and gauge interpretations require more dynamics.

[Design](plan.md) · [All levels](levels.csv) · [Proposals](solve.py) · [Witnesses](vectors.gz) · [Independent inequalities](check.py) · [Face quantization](trig.py)

Use the [LAW-0192 Hamiltonian](../../LAW-0192/current/README.md) with two modifications. Use the axial face-center line for both charged particles and the transverse gapped oscillator. At pitch a=2π/W, W=8 or 16, take m=sinh(a/2). Then w(0)=1 and

    cosh(a w(p)) = 3(cosh(a)+2)/(2+cos(ap)) − 2.

Use Wj/L reduced to the first zone. Round energies down on a 10⁻¹⁰ grid. The checker brackets π by Machin's formula with alternating arctangent remainders. It encloses cos and cosh through degree 38 by directed fixed-point recurrence at scale 10²⁷, allowing 10⁻¹⁷ for input, arithmetic and remainder. All arguments are at most π, so the first omitted term and its tail are below 10⁻²³ and the derivative magnitude is below 25. The product comparisons use 10⁻¹⁴ slack. Thus exact arithmetic verifies the finite dispersion inputs without trusting a floating floor.

Take one electric work parameter κ=e². Opposite static g charges cost κ more at one-site separation than at coincidence. A transverse oscillator of unit rest frequency in the normalization (a+a†)/√2 has transition h=e/√2. Set κ=2h² and positive h throughout. This is a postulated normalization, not forced by the Ward identity. The crossed electromagnetic test now has no second fitted coupling. The static meter is local, and the transverse oscillator has a supplied gap and independent kinetic law. The force per physical length varies with pitch. There is no massless photon or identification with the compact disk vacuum.

In the X=1 sector at total P keep both parent channels with one excited charge and all L² configurations of two g charges plus one photon. Emission carries q and changes the emitting momentum by −q. The bare excited offset is h²/L Σ[2w(q)−1]⁻¹, fixing the dressed one-body rest energy. Multiply photon amplitudes by √L. The two transition coefficients are then −h and −h/L. The capacitor contributes −κ/L within each block. The separate checker builds all rows by outgoing momenta and bounds the lowest energy by the smallest and largest component ratios Hv/v for a strictly positive vector. A large shift minus H is nonnegative, so the Perron bounds apply. The X-preserving coupling makes truncation within this sector exact. Counter-rotating terms and vacuum pair creation are absent. Their effect on a more complete model remains uncontrolled.

The reference T(P) is the minimum over all momenta of the dressed excited line plus g. The escaping photon plus g,g channel is bounded from below by the minimum of three free energies minus κ and lies above T throughout. This is a finite cluster comparison. For the lowest pair energy E(P) score

    [T(P)−E(P)]/[√(4+P²)−√(E(0)²+P²)] .

Compare charge, oscillator and pair slopes √(E(P)²−E(0)²)/|P| by max/min−1. The table uses outward summaries of live results over L=16,32,48,64 at P=2.

| W | Work | Speed spread | Gap ratio | Speed passes | Gap passes |
|---:|---:|---:|---:|---:|---:|
|8|1/2|7.99–8.48%|2.48–2.75|0/4|0/4|
|8|1/8|.92–.93%|1.75–3.21|4/4|0/4|
|16|1/2|2.36–2.90%|1.63–2.88|0/4|0/4|
|16|1/8|.46–.47%|1.46–1.85|4/4|0/4|

Full records include h=0 and two instantaneous comparisons. One uses free lines, the other matches the entire dressed one-body spectrum. For each, invert the rank-one rest secular equation to match the pair energy, then bracket its unique lowest moving root. The extra contact is restricted to the excited sector. Both rivals keep the static g meter, and an independent excited-state work measurement could separate them. No degree of binding is extrapolated to infinite volume. Two numerical starts propose witnesses. The fresh witness file is explicitly supplied to the checker in replay, correcting a filename oversight in the parent cavity script.
