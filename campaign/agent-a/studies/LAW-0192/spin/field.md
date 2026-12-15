# Separating the two spectral balls

**Certified, exploratory extension.** The main problem requires the same stencil to work freely and when dressed. A further test discards the free contraction condition while keeping exactly its affine moments on the undressed coefficients. At nonzero field the minimizer may depend on that field. This is a weaker, separate inverse problem.

| N | Free minimum | Joint minimum | Dressed-only minimum | Dressed-only upper norm bound at the exhibited K |
|---:|---:|---:|---:|---:|
|128|24|24|24|.9430|
|256|30|30|30|.9630|
|512|49|49|47|.99995|
|1024|68|68|65 or 66|.99990 at 66|

The 512 and 1024 results establish that dressing can admit strictly more evolving rows even though it spoiled the old near-saturated solution. In particular one cannot infer a dressed exclusion by importing a failed free test. The 1024-event separate decision at 65 remains open.

## Independent lower bounds at nonzero field

Let A=z⊙L where z is the saturated path average. The dual Y must pair to a fixed real v with every admissible A. On allowed support choose Y so that conjugate(z)⊙Y=M, where M is a rowwise linear combination of the five moment tests. Elsewhere choose Y=BD with auxiliary low-rank factors B and D. Each phase denominator is bounded strictly away from zero on this support by the interval computation. The optimizer uses QR on the columns of the test matrix divided by conjugate(z). This change matters because the dressing is not unitary entrywise.

[The separate checker](dressed.py) sums the squared residual bounds

$$
\|Y-BD\|_F^2 \le \sum_{\text{support}}\frac{\mathrm{upper}(|M-\bar z\odot(BD)|^2)}{\mathrm{lower}(|z|^2)}.
$$

In integer units B,D have scale 10⁹, M scale 10¹⁸. Intervals on z have scale 10¹³, which cancels. Round each quotient up to an integer, add to E, and call the real pairing v in units of 10¹⁸. Then g=2v−‖B‖²_F−‖D‖²_F must be positive and g²>4mE. This proves infeasibility by the same nuclear norm bound as the free dual. The [log](dressed.log) shows N,K, active events, g and 4mE after the label. Both dual checkers require the product of squared Frobenius norms of factors below 2¹²⁴ before signed 64-bit matrix products. Cauchy bounds even the absolute sum of each complex component by 2⁶². Gram, phase and pairing arithmetic uses arbitrary precision.

## Reproduction and search controls

Run **bash replay.sh** with Python, NumPy, SciPy, python-flint, Z3, Lean 4.19, g++17, Bash and coreutils. This verifies the embedded integer certificates without any optimization input from earlier studies. The sampler, path Taylor arithmetic, free dual data and base row parametrization are from LAW-0191 in PR #417 at 9d1b45d38ceeabd51e666f7dbfe90dbf27755e49. The free dual at 1024 is copied exactly. The three smaller dual files come from its build script. The checker verifies the history, support, equation and inequality data independently of the search. The [optional search](regenerate.sh) needs LAW-0191's 68 witness for initialization only. It writes separate new candidates to a caller-supplied empty scratch directory. Numerical trajectories and stopping indices may vary.

The [search diagnostics](search_notes.md) retain failures. The single-field trials at 512,K=48 started with failed .997-radius primal and .98 dual searches. The .9996-radius search reached a feasible K=48 and then K=47. At 1024,K=67 a .997-radius search succeeded, then .999 reached 66. At 65 the 600-step .999 trial ended near 1.00266. Neither that failure nor inconclusive .02 and .055 nuclear proximity tests prove a lower bound. Only checked certificates decide the table. Earlier 68 failure in the specified field, the no-fixed-component result, and the vanishing retarded determinant remain valid. At 128 the wider N/8 gate is excluded even without dressing. Retaining larger margin at 256–1024 uses extra initial events and does not prove covariance for arbitrary field strengths.
