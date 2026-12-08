# Which observations can establish a shared phase?

Let A and B be ideal unit phasors on the same selected launches, with calibrated rest harmonics in the ratio 1:2. Let a=E[A], b=E[B] and e=E[conjugate(A)B]. The common-interval hypothesis assigns A=U and B=U² for a unit phase U. This implies e=a and

$$|b-a^2|\leq 1-|a|^2.$$

The inequality follows on writing the central second moment as E[(U−a)²] and bounding its modulus by E|U−a|². For **just** the two marginal complex means, the disk and |a|≤1 also suffice to construct a compatible phase law.

## A distribution witnessing compatibility

When |a|=1, the only phase is a, with probability one. When |a|<1, write R=1−|a|². Choose any direction d with |d|=1. The straight line a+t d hits the unit circle at a negative parameter t₋ and a positive parameter t₊. The quadratic equation for these intersections gives t₋ t₊=−R. Put probabilities t₊/(t₊−t₋) at the negative endpoint and −t₋/(t₊−t₋) at the positive endpoint. Then E[t]=0 and E[t²]=R. The law therefore has first moment a and second moment a²+Rd².

Choose d² in the direction of b−a². The perpendicular chord with direction i d has the opposite centered second moment. Mix the two chords with probabilities (1+|b−a²|/R)/2 and (1−|b−a²|/R)/2. This realizes the two prescribed moments on at most four phases. For b=a² any d works. The three small Z3 checks in this supplement certify identities used in the chord variance and covariance algebra. The constructive argument and identification of the endpoints are given here. [Implementation](phase.py) · [Z3 statements](chords.smt2)

If the observed exchange also satisfies e=a, this same law reproduces all three ensemble means. Each support point can be converted to a nonnegative elapsed interval modulo one clock period when ω>0. Winding counts, absolute rate units, a consistent joint coupling on the original individual histories, and consistency of intervals on consecutive segments require additional evidence.

## What ensemble means conceal

Take the five equally probable fifth roots of unity. In a locked preparation A is such a root and B=A². In another preparation A and B are independent uniform fifth roots. Their individual phase distributions coincide between preparations. Their three complex readings a, b and e all vanish. Yet the independent preparation has B=A² on only five of its twenty-five possible pairs. Its second-harmonic joint reading H=E[conjugate(A)² B] is zero, compared with one for the locked preparation.

For unit phasors the measured mean-square disagreement on the accepted histories is exactly 2−2Re H. A value of zero implies B=A² with probability one on that population. The T133 simulation gives an ideal rotor reading from which the conditional Ramsey analyzer can be set. If A were an unknown qubit with only a single copy per launch, measuring its phase twice would require a different physical protocol. Preparation, common selection and readout visibilities matter to this test. [Control computation](selfcheck.py)

## Two certificates at finite precision

A triple of perturbed moments can obey the common law to within ε when each displacement is at most ε in absolute complex norm. We construct upper bounds by changing the first moment to candidate a′ and projecting b onto its admissible disk. Each reconstructed four-atom law certifies the resulting maximum displacement. For the joint test the predicted exchange is also a′.

To lower bound the displacement, consider u=(1,U,U²). The Gram matrix E[conjugate(u)uᵀ] is a Hermitian Toeplitz matrix with diagonal one, upper first diagonal a′ and top right entry b′. It is positive semidefinite. For an observed tentative matrix on a and b, take any unit vector v with negative quadratic form. Increasing that form to zero by perturbing the moments requires displacement at least

$$\frac{-v^*T v}{2\bigl(|\overline v_0v_1+\overline v_1v_2|+|\overline v_0v_2|\bigr)}.$$

For the joint test a may be replaced by any convex combination of the measured a and e, since both are within ε of a′ under the hypothesis. Half their separation supplies another lower bound. Numerics use a margin of 10⁻⁹ around the 0.01 criterion and retain any unresolved interval between the two bounds. Numerical roundoff margins apply to tabulated model expectations. Real finite tomography would require error propagation for the correlated conditional readings.
