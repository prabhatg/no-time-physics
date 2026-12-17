# Almost local friction with no visible heat

[Prediction](plan.md) · [Response](run.py) · [Trajectories](run.log) · [Finite challenge](finite.md) · [Independent Hamiltonian test](finite.cpp) · [Echoes](finite.log) · [Algebra](Tower.lean) · [Bounds](check.log)

The [LAW-0254 rapid rival](../../LAW-0254/gravity.md) needed Γ/mI=.3 y⁶. **A local action can approximate the depletion closely while leaving the visible sector empty.** A massive scalar continuum produces the apparent friction and a residual trace near G⁴. Finite sets of fields can return a pressure signal before returning any substantial energy.

## Constructive rival

Use the same initial potential V=G⁴(1−y⁴)², y=φ/v₀ and mI²=32G⁴/v₀². In the Jordan frame add canonical real scalars Xⱼ with potential

    V_extra = Σ (mI rⱼ)² [Xⱼ−dⱼ F(φ)]²/2,     F=v₀ y⁴/4.

Assume no visible-sector coupling for this rival. Compare homogeneous classical trajectories in flat spacetime over the microscopic interval, with z=mI t_J. Write p=y', u=y³p and wⱼ=rⱼ²dⱼ². Initialize the fields at their instantaneous minima with zero velocities. Define Cⱼ=F/v₀−Xⱼ/(dⱼv₀), Sⱼ=Xⱼ'/(dⱼv₀rⱼ). Then

    Cⱼ'=u−rⱼ Sⱼ,     Sⱼ'=rⱼ Cⱼ
    p'=y³[(1−y⁴)/4−Σ wⱼ Cⱼ]
    ρ_X/G⁴=16Σ wⱼ(Cⱼ²+Sⱼ²),     P_X/G⁴=16Σ wⱼ(Sⱼ²−Cⱼ²).

The tower energy derivative is 32u Σwⱼ Cⱼ and cancels the scalar work exactly. Take the positive weight density 2γΛ²/[π(r²+Λ²)] dr on r≥0, γ=.3. Its cosine transform is K(z)=γΛ exp(−Λ|z|), by even extension and the pole at iΛ. Each C+iS is the retarded integral of exp(ir(z−s))u(s). Hence ΣwC=γY with Y'=Λ(u−Y). At high Λ this produces the desired y⁶ loss law on slowly varying homogeneous sources.

There is a different contraction for pressure. In the squared complex response the two retarded arguments add, so K(2z−s−t)=γΛ exp(−Λ(z−s))exp(−Λ(z−t)). It follows exactly that

    P_X/G⁴=−M,   ρ_X/G⁴=B+M,    M=16γY²/Λ,   B'=32γY²,   B(initial)=0.

The trace contribution is B+4M. B is a monotone integral of coherent work. There is no thermal ensemble, scattering, visible entropy production or baryon source. The Markov limit matches the leading scalar depletion, but assuming radiation would change the trace by B once M is negligible. Even the [earlier interpolated equilibrium EOS bound](../../LAW-0253/pressure/README.md) F/b≤.30 would still leave a difference over .5 for matched unit energy. A temperature such as the parent's 619 GeV cannot be assigned to these hidden fields. Their subsequent cosmological dilution, mixing and decay are uncomputed.

## Tests and falsifiers

The [response calculation](run.log) integrates the full causal system with LSODA, and the Markov reference with DOP853. L=0 in the file denotes the Markov limit and its bookkeeping pressure is the hidden limit. The time origin is the would-be conservative upper turn. Launch on the zero-loss scalar orbit at y=.05 or .025 with no prior tower excitation. The small friction preceding launch is omitted. For y=.05 at tighter tolerance, the first 99% transfer occurs at z≈30.293,12.267,12.457,12.492 for Λ=1,10,100,1000, compared with 12.496 for local friction and about 12.54 at the parent's sampled 3D event. The target case Λ=100 changes the cumulative transferred energy by at most .00151 against the local solution on a .05 time grid from −15 to 150. Varying launch and tolerance changes that onset by under .00003. The zero coupling control does not deplete. A trajectory match is not a comparison of fitted detector observations.

The [post-score test](finite.log) evolves every oscillator explicitly with midpoint masses rⱼ=(j+.5)δ and the density times δ as weights. A half drift in y changes C by ΔF/v₀. Freeze y for a full oscillator rotation and integrate its force using ∫C dz=ΔS/r. Then repeat the half drift. This symmetric Hamiltonian splitting never assigns irreversible heat. At δ=.01, 6000 modes up to 60 mI and step .005 the first sampled 99% transfer is at z=12.4563, the tower holds effectively all the energy at 150, and the largest sampled total energy error is 1.57×10⁻⁵. Doubling the cutoff keeps the onset within one .04 sample. Step halving reduces the balance error by roughly four.

The midpoint kernel reverses sign after 2π/δ. Pressure samples twice the elapsed phase of a narrow pulse. At δ=.03 a pressure echo of −.769 G⁴ occurs near z=104.78, close to π/δ, even while the scalar fraction after z=30 stays below .000066. At δ=.05 with 1200 modes, pressure echoes near 62.86 and the scalar later regains about .653 of the original energy. Removing the continuum idealization can therefore change both pressure history and reversibility.

## Spatial and spectral costs

For positive frequency Ω and momentum k in mI units, the retarded term acting on F/v₀ has symbol ∫dw(r) [k²−(Ω+i0)²]/[r²+k²−(Ω+i0)²]. Only timelike frequencies reach a tower pole. Dividing its negative imaginary part by γΩ gives

    sqrt(1−s²) Λ²/[Λ²+Ω²(1−s²)],     s=|k|/Ω<1,

and zero for spacelike modes. At Ω=1 and Λ=100 this gives .800 at slope .6 and .141 at .99. A delayed planar profile with s<1 is consistent with a Lorentz boost of the homogeneous response, including the energy flux. For a general patch a friction law local in simulation time loses this information. Metric durations, momentum and lengths are inputs. A fundamental metric twin remains possible.

The positive square keeps the static potential along X=dF unchanged and suppresses the coupling as y³ at the pivot. The coefficient of its F² term scales as γΛ=30 in the continuum, or 10.32 in the 6000-field example. The relation to the linear mixing term is assumed. Static preservation does not protect the propagating mass. At the minimum the homogeneous linear response has denominator s²+1+γΛs/(s+Λ) in Laplace units. At Λ=100 the damped frequency is about .99015 mI with decay .1504 mI. The pole is broad. The continuum has unbounded species and extends to zero mass. The static shifts have divergent unweighted squared norm at the infrared end. Use the retarded limit in the weighted energy norm or the explicit finite regulator. No radiative protection, pivot refit or viable UV completion is claimed.

As a comparison, one massless vacuum gauge channel with slope 1/v₀ gives mI²/(64πv₀²)=4.149×10⁻¹³ in width units, requiring about 7.23×10¹¹ equal channels at leading order. A single effective coupling would need inverse strength 1.39 GeV, below the pole, with no weak EFT hierarchy. A daughter mass .1T blocks the two-body channel at the proposed 619 GeV. One Dirac pair getting all its mass from a linear Yukawa has Γ/mI=mI² x(1−x)^(3/2)/(32πv₀²), x=4m_f²/mI². The factor is below .186, so Γ/mI<1.55×10⁻¹³ even before Pauli blocking. These restrictions do not exclude other visible nonequilibrium channels.

Run bash replay.sh or bash replay.sh --skip-lean in the enclosing environment. Fifteen Lean results check algebraic implications. Six Z3 exclusions and three witnesses apply only to their encoded constraints. Arb at 128 and 192 bits checks constants and brackets the cubic pole. Kernel integration and spectral arguments are analytical. Both dynamical solvers are numerical. Neither proves a cosmological history.
