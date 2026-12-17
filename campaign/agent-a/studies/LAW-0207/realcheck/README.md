# Independent real-radiation check

Received the external-leg amplitude, integration measure, limits, masses and coupling. Derived the contraction separately before seeing the other evaluator's answer. [Frozen test](plan.md) · [Exact traces](trace.log) · [Numerical data](calc.log).

**Certified algebra.** Use (+−−−), x=p·k, y=q·k, w=p·q, t=m², A=t+2x, B=t+2y. Moving slash k past the second gamma matrix puts the amplitude before γ₅ in the form a^μ+rγ^μ slash k, with a=2p/A−2(q+k)/B and r=1/A+1/B. Thus k·a+rt=0 as checked by [Z3](algebra.py). The spin sum uses γ₅(slash q−1)(−γ₅)=slash q+1. Contracting with minus the metric gives

    −4 [(w+1)a² + 2r((a·p)y−x(a·q)+(w+1)a·k) + r²(−4xy+2tw+4t)].

The kμkν/t piece vanishes by conservation. [Exact Dirac matrices](exact.py) independently evaluate the unsimplified amplitude, clearing the two denominators before the trace. All 30 positive rational values agree. This exact extension was added after the numerical check. [Numerical matrices](calc.py) instead sum the two transverse vectors and (|k⃗|,0,0,k⁰)/m in the pair rest frame. All cases agree with the contraction and its reflected angle within 10⁻¹⁰ relative. Terms below 10⁻¹³ in magnitude display as zero. For m=.5,s=16,v=6,c=1 the longitudinal contribution is 2.883801 of 20.451573.

**Numerical.** Integrate over s from (2+m)² to 20, v from 4 to (√s−m)² and c from −1 to 1. Multiply the angle average by √λ(s,v,t)√(1−4/v)/[s(s−1.99²)²] and .49969810429996/(256π⁴). Both invariant integrals use a sine-squared map. The 32,64,128 point Gauss–Legendre evaluations agree to displayed digits. Before weighting, results at m=.25,.5,1 are .0004640322332697, .0001545654912151, .00002160536339731. The last mode requires a separate factor 1/16 for the two-vector model. This checks the supplied normalization conditionally, without certifying the integral error or the physical cutoff.

Run `bash replay.sh` here.
