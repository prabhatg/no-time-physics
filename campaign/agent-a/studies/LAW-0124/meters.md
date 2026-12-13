# Backaction from two finite probe clocks

This [separate test](extension.md) adds a conditional energy penalty to the same closed graph. Work in the basis that undoes the vertex gates. The R load sign s=±1 becomes an orthogonal label in the pulled-back payload. For two independent, degenerate dual-rail qubits initially in +X, each with a fixed excitation, put

$$H_{s,z}/J=H+\Pi_R[\beta+s(\delta+\lambda_1 z_1+\lambda_2 z_2)],\quad z_i=\pm1.$$

Here H is the dimensionless graph. In the physical basis this extra term senses the right load displacement and probe arms. The bare transfer between stake and load is resonant. The static interaction energy shifts the full dynamics. Its expectation plus the hopping energy is conserved in every branch, checked numerically in [meters.py](meters.py). No external switch turns it off. A common gap imperfection β is distinct from the cost δ of positive versus negative displacement.

For fixed arm values the motion is a graph with offset d. Let U_d be the timed propagator and f_d its right weight from a localized launch. With equal initial arm weights the two sign acceptance factors f₊,f₋ are the respective averages of four such weights. At a positive denominator,

$$C_{read}=\frac{(1+C) f_+-(1-C) f_-}{(1+C) f_++(1-C) f_-}.$$

The same expression applies to dephased weights. It is a ratio of averages. Here s=AB and the selector is truthful.

## Symmetry control

Color the doubled graph by word parity XOR side. With Γ the corresponding diagonal sign and H real, ΓHΓ=−H. The diagonal offset commutes with Γ. Complex conjugation and Γ therefore take a solution at d to one at −d. Any initial state invariant up to phase under this antiunitary gives equal position probabilities for the two cases. This includes a localized launch. Averaging β and −β fairly and independently pairs each positive-sign arm with the negative-sign arm at the opposite setting. Pool **counts**, then take the ratio. This removes sign filtering for every parameter, without measuring that parameter. It also holds at β=0 alone. A coherent real superposition of the launch and the normalized symmetric one-flip state of bank one violates the premise. At β=0 with the probes disconnected, the difference reaches 0.032807 in the diagnostic grid.

## Independent exact solution for dephasing

At g=1 the invariant permutation-symmetric sector has eight weights per half. In uniform amplitude per word coordinates the row at weight i couples to i−1 by −i and i+1 by −(7−i). The binomial metric makes this matrix self-adjoint. For each of seven nonnegative offsets the characteristic polynomial has nonzero discriminant. Hence the commutant is spanned by powers 0 through 15. Energy dephasing of Π_R is its orthogonal projection onto this commutant in trace inner product. Solve the rational Gram system Gᵢⱼ=Tr(H^(i+j)), bᵢ=Tr(HⁱΠ_R) and evaluate the resulting polynomial at the launch. [Rational data](pinch.csv) · [Independent computation](pinch.py).

With δ=1/2, β=+1/2 and zero λ, f₊=0.174473 and f₋=0.5. The positive forecast reverses to **−0.222697** on the right. Opposite β gives +0.678510. With λ₁=1/8 and λ₂=3/8 the respective means become +0.136045 and +0.432494. The fair pool returns +0.291246 in both experiments. These results quantify the disturbance introduced by physically connecting the probes. [Full table](meters.csv)

## What the clocks compare

Write ψ_z=Π_R U_{s,z}|launch⟩/2. The conditional complex dial Xᵢ+iYᵢ equals twice the sum of ⟨ψ_z|ψ_flipped⟩ over the two assignments with zᵢ=+1, divided by the sum of all four squared norms. An isolated R hold predicts exp(2i s λᵢ Jt/ℏ). In that limit dial two is the cube of dial one. During repeated coherent exchange neither dial need have unit contrast or encode a single duration. At dimensionless evaluator parameter 9, β=0, s=+1, the two readings are (0.44625,0.84106) and (0.81549,0.09442). Their phases and contrasts fail the simple hold rule. Reversing s reverses both Y signs. [Dials](dials.csv)

These dials are separate physical qubits sharing a supplied interaction family and phase preparation. They do not independently establish a common spacetime interval. The parameter grid audits the equations. No clock value is used to set the actuator or choose a successful trial.
