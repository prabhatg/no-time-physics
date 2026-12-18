# Independent finite-source check

[Protocol](design.md) · [Code](determinant.py) · [Raw curvatures](determinant.log) · [Follow-up](extension.md) · [Exact check](uniform.py) · [Errors](uniform.log)

I received the operator, boundary conditions, sources and required normalization. I used no momentum-kernel code or expected values. For f=cos(qu), retain position u=x₄ and Fourier transform the other three directions on the 4⁴ periodic grid. For the oblique case choose u=x₁+x₂ modulo four, with spectator coordinates x₂,x₃,x₄. A shift in x₁ advances u by one, while a shift in x₂ also carries its spectator phase. In either case there are 64 blocks of order 16. No low-momentum projection is made.

Let Tⱼ be the forward shifts. Insert a gauge source by multiplying a forward row by exp(i t f), using the adjoint for reverse transport. A metric source enters the free difference (Tμ−Tμ†) via a factor (hₐμ(row)+hₐμ(column))/4 times γₐ, as specified in the design. The scalar Wilson term stays fixed under h. Evaluate the determinant of I+D(0)⁻¹[D(t)−D(0)] in every block. Check the phase of the product, and form F(t) from minus the log modulus divided by the site count and mean f². The raw centered estimates are d(t)=[F(t)+F(−t)]/t². The last columns of the log use R(t)=[4d(t)−d(2t)]/3.

| Curvature R(.0025) | q=0 | π/2 | π |
|---|---:|---:|---:|
| A₁ | −.35499592 | −.13810750 | −.11474812 |
| A₄ | −.35499592 | .00000000 | .00000000 |
| h₁₂=h₂₁ | −.22052480 | −.20346104 | −.19097743 |
| h₁₁=−h₂₂ | −.21204982 | −.20115238 | −.19078287 |
| Oblique two shears | −.44104961 | −.30465957 | −.20332645 |

**Numerical.** The largest change between the final two extrapolants is 9.89×10⁻⁸ for the uniform link, just inside the fixed tolerance. A longitudinal nonconstant A₄ is pure gauge. The constant A₄ changes the winding phase around the torus. Its sizeable curvature is a finite-box effect. Negative raw values alone do not determine the sign of a long-wavelength derivative term.

**Exact rational follow-up.** A uniform link shifts one momentum p by t. The spin determinant is S² for S=x²+1−2x cos(p+t)+Σ⊥sin²pⱼ and x=17/4−Σ⊥cos pⱼ. At zero source, both cosine and sine squared are integers on this grid. Summing −2[S″/S−(S′/S)²] per site gives a rational result. The original R(.0025) differs by 6.57×10⁻⁹. One more halving lowers the difference to 2.73×10⁻¹⁰ here. This check does not bound the general discretization error.

Run `bash replay.sh` with Python 3.10+ and NumPy. The primary tests retain their 10⁻⁷ threshold. Replay allows 2×10⁻⁹ for floating-point variation in each logged entry.
