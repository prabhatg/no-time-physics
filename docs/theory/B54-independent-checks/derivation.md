# From a local support-force gradient to a shell profile

Let f(r)=1−2m/r in the initial static annulus. A supported probe measures proper acceleration A=m/(r²√f). A rod measures dℓ=dr/√f. The finite, signed force-gradient reading is S=[A(l)−A(h)]/∫ₗʰdℓ at inner and outer radii l,h. Differentiating A with respect to proper radius gives a positive decreasing function

$$
g_m(r)=-dA/d\ell=2m/r^3+m^2/(r^4 f).
$$

The finite reading is the weighted mean of g with weight 1/√f. For positive mass below the horizon bound m<l/2, ∂g/∂m is strictly positive. The derivative of the weighted mean also contains the covariance of g with ∂log(1/√f)/∂m=1/(r−2m). Both decrease with r; the covariance is nonnegative because twice that covariance is the expectation of the product of their two differences on independent draws. Thus S increases strictly with m. This supports a unique source-strength inversion with fixed geometry, unit gain and the assumed spherical annulus. The local quantity g includes the acceleration of the supported probes. A freely falling radial tidal instrument has a different response.

In the B51 junction law, proper emitted energy e=qκ lowers the annular mass by e√f₀(a)+e²/(2a). Consequently a larger positive κ lowers S, so the upper endpoint of the measured gradient interval gives the lower endpoint of the κ interval. One can also write the inverse as κ=a[√f₁(a)−√f₀(a)]/q. Our calculation integrates the distributed g over the arm, inverts for the final annular mass, and then recovers κ.

If the scalar gradient alone had an unknown gain γ, it would supply the single equation γ[S(m₁)−S(m₀)]=y. Raising the fitted κ by 25% and lowering γ to 0.80010 leaves the central y unchanged. This example tests the role of calibration. B51 declares calibrated supports and also archives their individual readings. Its full short record contains more information than this unknown-gain scalar. Under the synthetic error model the high-radius channel's common additive bias cancels on subtracting its before and after values within a shot. The 64 high-channel differences span 9.1×10⁻¹³ in the exported values. The proper arm lengths are also deterministically quantized. The uncertainty quoted for the registered contrast must be interpreted with that channel selection; no corresponding noise floor has been established for an actual physical meter.

## An exactly matched short record with a different long-distance measurement

For the spatial profile comparison, both alternatives keep precisely the nominal calibrated instruments. Before the pulse the mass is m₀ throughout the annulus. After proper energy e has left the source, write Δm for the loss of central ADM mass. In the transparent preparation all of it reaches b. In a second preparation a supported thin shelf at s=a+0.48(b−a) retains the fraction η=1/2 of Δm, and the remainder reaches b. The inner mass is mᵢ=m₀−Δm in both examples. Between s and b it is mⱼ=mᵢ+ηΔm. Outside b the total mass stays fixed. This piecewise vacuum geometry requires stress at the supported surfaces. The statistical short fixture probes the interval entirely below s, so its local support accelerations and proper arm length are equal in both preparations. Even noiseless access to both force channels leaves this particular profile undetermined.

Let F(m,r)=√(1−2m/r). For r between s and b divide the static lapse F(mⱼ,r) by F(mⱼ,b) to express it in surface proper time. For a<r<s the continuity of the metric induced on the shelf gives

$$
N(r)=\frac{F(m_j,s)}{F(m_j,b)}\frac{F(m_i,r)}{F(m_i,s)}.
$$

The constant matching factor cancels out of dlog(N)/dℓ and cannot be detected by either short support accelerometer. It does affect a frequency comparison with b. Radial proper distance is ∫dℓ and round-trip radar duration on the b clock is 2∫dℓ/N. Above s, increased enclosed mass strictly increases the rod integrand. Our first implementation integrates these quantities and the second checks each vacuum segment using the antiderivatives √[r(r−2m)]+2m ln(√r+√(r−2m)) for distance and r+2m ln(r−2m) for coordinate light time. No coordinate distance or source-to-mass conversion is derived from microscopic quantum mechanics here.

When two profiles yield identical short data but their predictions for an instrument differ by d, any single estimate formed solely from those short data must differ from at least one profile by at least |d|/2. This is an identification limit conditional on allowing the additional shelf. If a known apparatus rules out a shelf, its transfer model can legitimately use that information. The supplementary calculation specifies static endpoints only; it provides no predictions for the intermediate motion or absorption history of the shelf.

The Z3 file checks three elementary inequalities used in the argument. The shell matching, derivative and weighted covariance arguments are given directly in this document. [Algebra checks](shape.smt2) · [Primary source-meter design](../../../experiments/G217/protocol.md)
