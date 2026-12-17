# Identical central data, opposite energy flow

[Plan](plan.md) · [Primary cases](test.log) · [Extension](extension.md) · [Second variation](second.log) · [Fine control](high.log) · [Proofs](Shell.lean) · [Arb and Z3](check.log)

An expanding hyperboloid exactly realizes the [previous spreading law](../../LAW-0255/front.md). Add two opposite smooth velocity perturbations on an exterior annulus. The resulting preparations agree on an open central ball and have equal total energy. At the first descending crossing through y=1 the center can lose energy in one case and gain in the other. This challenges universality on radial Cauchy data. It leaves the previous restricted soft Gaussian forecasts intact. No selection probability for these engineered profiles is implied.

## Calibrated pair

Use the flat canonical scalar with U=(1−y⁴)², f=−U′/32, y_tt−Δy=f(y), p=y_t, e=16p²+U. Drop drag. Time t and radius r are supplied in inverse inflaton masses. Take R=300, s=√((R+t)²−r²), Y=F(s−R), F(0)=.25 and positive F′(0) from e₀=.99945. Then (∂s)²=1, □s=3/s, and F″=f(F)−3F′/s solves the PDE exactly on the relevant cone. The three principal curvatures are all 1/R at launch. Base time T=11.2209132 and loss L₀=.05428887 are numerical.

Write P(r)=Y_t(0,r). Set x=(r−d)/1.5 and q=exp(1−1/(1−x²)) inside |x|<1, zero elsewhere. Use initial velocity P+A b with

    b(r)=d² P(d) q′(x)/(r² P(r)).

Take b=0 off the annulus. The change between opposite signs of A in integrated energy divided by 4π is 64A∫r² P b dr=0. Both differ from the unperturbed energy by 16A²∫r² b² dr. The field itself is unchanged. These standing initial disturbances have incoming and outgoing parts. Smooth continuation beyond the last measured radius can be identical in both cases. The supplied shell costs additional bandwidth and preparation. It does not represent a realization from the earlier band limit.

| d | A | Loss at h=1/64 | Loss at h=1/128 |
|---:|---:|---:|---:|
|10.25|+.0001|.062968|.062895|
|10.25|−.0001|.045153|.045158|
|10.25|+.001|.121256|.121522|
|10.25|−.001|−.067263|−.066496|
|9|+.001|.028575|.025312|

Even the smaller d=10.25 pair forces a minimum worst relative error (L₊−L₋)/(L₊+L₋)≈16.4% on a single common forecast at the finest mesh. For A=−.001 the r<2 core gains .38% while r<5 loses 4.78% by the crossing. Local work and outward transport can coexist. A coarse apparent reversal at d=9, A=.001 vanishes under refinement. For d=16, first possible signal 14.5>T, both centers reproduce the control on the primary finest mesh. The exterior cannot affect a central observer before communication. A simultaneous launch-slice forecast using that exterior requires advance preparation or a distributed array.

## Conditional analytic obstruction

Assume smooth dependence on the velocity perturbation and a transverse simple crossing T. The variation D satisfies □D=V D with V=f′(Y), initial displacement zero and velocity b. Set W=rD with odd radial extension. Then W_tt−W_rr=VW. At t=T let v=F′(T)<0 and H=3/(R+T). Differentiating the event condition and the energy gives T′=−D/v and

    L′(0)=−32v [D_t(T,0)+H D(T,0)].

For an analytic challenge use a thinner annulus of half-width δ centered at d=T, with b=T P(T)q′((r−T)/δ)/(r² P(r)). The same energy cancellation holds. Put a=rb. By smoothness and P(T)>0, M=sup|a| stays bounded as δ decreases. We have a(T)=0 and a′(T)=−2/δ. The free odd wave contributes a(T) to D and a′(T) to D_t at the center.

Here is why the potential cannot generically cancel this leading derivative. Restrict to |r|≤T−t. Finite propagation confines W inside that cone to two strips T−t−δ≤|r|≤T−t. The odd d'Alembert integral for W contains half the integral of a over [r−t,r+t] and the time integral of half the integral of VW over each backward section. With C bounding both |V| and |V_r|, the strip lengths give

    U=sup|W| ≤ Mδ+CTδU,    sup|W_r|≤ B=M+CTU.

The latter follows by differentiating the integration limits. Oddness yields D(t,0)=a(t)+∫₀ᵗ (VW)(τ,t−τ)dτ. Differentiating once gives an error ≤TC(U+B) in D_t since W(τ,0)=0. Thus D_t+HD differs from −2/δ by ≤TC(U+B)+|H|B, bounded as δ→0. Opposite small A therefore change loss at first order even with identical initial energy between signs. This establishes nonuniqueness under the smoothness assumptions. The finite 1% failure is numerical. For illustration if M,C≤8, T≤12, |H|≤.01, δ=.001, the error bound is <918 against 2000. Arb checks this conditional arithmetic only.

## Correction and limitations

[Solver](shell.cpp) evolves D and the second variation E with source VE+f″(Y)D² around the unperturbed PDE. At the event let a₀=F″(T), j=F‴(T). Then T″=−(E+2D_t T′+a₀T′²)/v, v′=D_t+a₀T′, v″=E_t+2D_tt T′+jT′²+a₀T″ and L″=−32(v′²+vv″). [Primary](test.py) L₀+A L′ meets .001 absolute tolerance in all four small near-shell cases at h=1/32. [Quadratic](second.py) improves 4/4 medium and 2/4 large cases there. The second coefficient for d=10.25 shifts from −120558 to −45396 at h=1/64. These are same-discretization response tests. Sharp bumps need high resolution. A finite set of central gradients alone cannot supply this retarded correction.

The grid uses rᵢ=(i+.5)h, h=1/L, fourth-order central Laplacian on r y divided by r with odd extension, zero exterior bond coupling at 40 and RK4 step h/4 to t=13. Rewriting as differences gives couplings cᵢⱼ=(rⱼ/rᵢ) times the usual fourth-order off-diagonal coefficient, with signed radii before reflection. Thus rᵢ²cᵢⱼ is symmetric, even across the inner reflected bond. Each endpoint gets 8cᵢⱼ(yⱼ−yᵢ)² in gradient energy. Signed inward work 16h rᵢ² cᵢⱼ(pᵢ+pⱼ)(yⱼ−yᵢ) is integrated at RK stages. Residual relative to initial energy sampled every .25 at radii 2,5,40 stays below 5×10⁻⁹ on L=32. Center uses (9y₀−y₁)/8 and cubic temporal interpolation. PreError tests deviation from F through min(11,d−2.5). Flux entries divide by initial enclosed energy, Etot omits 4π. The [fine log](high.log) reuses the primary header through bal. Every run checks a single sampled descending crossing.

No validated enclosure of the PDE, derivative response or integrated energy residual. Nine Lean results cover algebra, five Z3 exclusions and two witnesses check reduced implications. Arb assumes rounding boxes on the printed fine losses. Neither duration nor radius emerges from these records. A metric twin survives. Run bash replay.sh or bash replay.sh --skip-lean.
