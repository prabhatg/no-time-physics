# Independent check of the exploratory charged repair

Run python ind410.py repair.txt with mpmath. The supplied coordinates, input table, matching convention and gauge point are shared. I inspected the fit scripts and used the supplied gauge function to obtain $M_I=513974356.2636227$ GeV and $M_U=2.679619152712922\times10^{16}$ GeV. The check hardcodes those inputs, repeats the table interpolation and uses no project functions. No refit or neutrino likelihood enters.

I computed the spectra from Hermitian products at 60 decimal digits and recovered $\sin\delta$ from the determinant of the left commutator, checking the sign against an independent quartet. I recovered $\cos\delta$ from $|V_{ts}|^2$. This attacks both a conjugate-phase solution and a spurious match from unstable small singular values. All two-by-two minors of $T=yy^T$ vanish to the working tolerance and its norm is nonzero in both rows.

|One-based row|Charged χ²|J|δ in radians|Norm of T|Right us magnitude|Right cb magnitude|
|---|---:|---:|---:|---:|---:|---:|
|4|2.403e−21|+3.6378883e−5|1.139|.00336683|.41375450|.16940791|
|8|2.512e−21|+3.6378883e−5|1.139|.00337166|.40750599|.16640896|

Both pass the charged targets. Their right mixing differs in rephasing-invariant magnitudes. At each solution the thirteen charged pulls have numerical differential rank thirteen in fifteen coordinates. The smallest nonzero singular values are 2.95347 and 2.35269 respectively. Appending the two right magnitudes shown in the table gives a square Jacobian with smallest singular values .00105214 and .00209586. Changing the central-difference step from $10^{-11}$ to $10^{-17}$ changes its Frobenius norm of differences by less than $10^{-13}$. This is numerical evidence of two physically distinguishable local freedoms given an independently accessible right-handed current. It supplies no rigorous interval certificate, leave-out prediction or model preference. A claim of unique flavor reconstruction would fail.
