# A local completion and a test of what it protects

[Lean](Local.lean) · [Phase and parity checks](exact.py) · [Arb](contact.log) · [Gauge consequence](bridge.md) · [Extra mode](geometry/README.md) · [Current measurements](sources/README.md)

**Scope.** A trial N=1 effective action specifies a gravity and matter sector. The QCD susceptibility, trace interaction, late vacuum adjustment and thermal history are still supplied. The conditional tests below do not construct a full supersymmetric embedding of those inputs. Use the standard [chiral and vector multiplet action](https://arxiv.org/abs/hep-ph/9709356) and [supergravity soft-term conventions](https://arxiv.org/abs/hep-ph/9707209). The superpotential is denoted by 𝒲. W(z) continues to denote the matter contribution to vacuum energy.

## Holomorphic mass source

Introduce singlets S,T,X and a hidden field Y, where Y is unrelated to the imaginary component of Φ in earlier notation. Use S=Φ/2, T=Φ*/2 on the order trajectory, Φ a complex number with canonically normalized real components. S and T are independent chiral fields before restriction. Their two kinetic terms add to |∂Φ|²/2. Put

    F(S,T)=G²[1−(4ST/f²)²]
    P = (2m/f) S L·Lc + (n/f) T N²
      + N [yᵤ L·Hᵤ + y_d H_d·Lc]
      + Σ_R (2M_R/f) A_R R·Rc
    𝒲 = 𝒲_MSSM + XF + P + 𝒲_hidden + 𝒲_contacts + 𝒲_decay .

Here · uses the invariant gauge contraction with the signs chosen to give positive neutral entries. R=D,U₁,U₂,Q₁,Q₂ with A_R=S,S,T,S,T. Include ordinary SU(3), SU(2), U(1) vector multiplets, gluino, wino and bino. Use the two Higgs doublets, their higgsinos and the SM matter superfields. At neutral vevs vᵤ/√2 and v_d/√2 choose yᵤ sinβ_H=y_d cosβ_H=y/√2 and v²=vᵤ²+v_d². This reproduces the parent neutral block

    M_n = [[0,mφ,yv/2],[mφ,0,yv/2],[yv/2,yv/2,nφ*]],  φ=Φ/f,

with m=1100, n=9059.320649, y=.02549897756 and v=246 in GeV conventions. The charged block has off-diagonal −mφ. Each colored pair has off-diagonal M_R φ or M_R φ*. A single chiral field and its complex conjugate cannot both appear in a holomorphic superpotential. The second order field solves that problem at the cost of extra modes.

In a canonical global theory V_F=Σ|𝒲ᵢ|². At vanishing matter backgrounds the scalar quadratic term is χ†M†Mχ plus ½Σ 𝒲ₖ*𝒲ₖᵢⱼχᵢχⱼ+h.c. The additional term vanishes if the nonzero auxiliary sources have no such derivative. With only X carrying F and no direct Xχχ term this is true along the trial trajectory. For each gauge factor include V_D=g²Σₐ(Σχ†Tᵃχ)²/2 and the √2 g χ†Tᵃψ λᵃ vertex plus conjugate with the usual phase convention. At D=0 there is no extra background D splitting for zero-vev exotics. Generic broken electroweak backgrounds have D or Higgs F terms. The simple control uses a D-flat Higgs direction and zero Higgs auxiliary fields, which is an assumption, not a solution of electroweak symmetry breaking. A nonzero μHᵤH_d generally violates it.

Lean proves that the |S|²|χ|² coefficient in a single canonical norm square is exactly |g|², and checks the aligned off-diagonal cross term. In a supersymmetric renormalization scheme the renormalized F couplings still come from one superpotential with canonical wavefunction normalization. Gaugino vertices are compulsory. The isolated nonsupersymmetric .01332 drift from LAW-0272 cannot be carried into this multiplet. Couplings still run. Higher Kähler operators, soft thresholds, background auxiliaries and pole corrections must be included outside the exact control. The [gauge responses](sources/README.md) test the three normalized discontinuities and their failure with a split scalar, without assuming that gauginos cancel every observable correction.

## Two distinct parities

Assign ordinary phase charges (2,−2,0,0) to S,T,X,Y and (−1,−1,1) to L,Lc,N. Higgs charges vanish. Colored pairs have total −2 or +2 opposite their mass source. This preserves the earlier color winding sum 1. On the positive ST branch the QCD vacuum count is one at fixed product. The global theory also admits the negative product branch, as the [geometry audit](geometry/README.md) shows. QCD winding on one circle does not count disconnected circles.

The ordinary π rotation acts identically on fermions and scalars in each multiplet. With neutral SM fields it forbids the desired single-scalar decay. Instead test a residual discrete R transformation reversing the superspace coordinate. S,T,X,Y, both Higgs and L,Lc,N superfields are even. Ordinary quark, lepton and exotic colored superfields are odd. Components of opposite spin statistics have opposite parity. This allows L·ℓₑ μᶜ in the superpotential and makes gauginos, the gravitino and the L fermion odd. It survives the SU(2) and SU(3) instanton phase tests. A constant superpotential is compatible with this discrete symmetry and breaks a continuous R charge two selection. These are limited anomaly checks.

The parent χ₊†ℓ_τ μᶜ is nonholomorphic. The R choice alone permits additional mixings and does not fix the old decay widths. Ordinary phase conservation for the first Yukawa needs, for example, a lepton family charge difference +1, or a spurion. A possible second component decay uses a nonholomorphic operator with Y† and Lc†, with a spurion or family rephasing as well. The flavor constraints, proton safety and extra odd relics have to be checked again. There is no proof that all scalars disappear in this new theory. The continuous phase is already explicitly broken by the inherited trace coupling. If a lighter R-odd state exists, R parity alone cannot guarantee L stability.

## Local supersymmetry and a counterexample at tree level

Use reduced Planck mass M, Dᵢ𝒲=∂ᵢ𝒲+Kᵢ𝒲/M² and

    V=e^(K/M²)[Kⁱʲ̄ Dᵢ𝒲 Dⱼ𝒲* −3|𝒲|²/M²]+V_D .

For canonical K, vanishing constant and pure X breaking, e^(|Φ|²/(2M²)) gives +3H² at the hilltop, above the inherited .052662H² test. The choice K₀=|S−T*|² makes K₀ and both first derivatives vanish along T=S*. The holomorphic piece is a Kähler transformation only if 𝒲 is transformed with it. We keep the displayed 𝒲 fixed. The kinetic metric is still canonical. The shift is broken by the superpotential, which makes a radiative test essential.

Take Y nilpotent (scalar absent, nonzero auxiliary required) for w>0, X ordinary with a stabilizing quartic. With real coefficients and Q=Σχ†χ for exotic matter only, choose

    K=K₀+|X|²−|X|⁴/Λ²+|Y|²+Q+(c|Y|²+d|X|²)Q/M²
    𝒲_hidden=wM²+√3 wM Y
    𝒲_contacts=Y(rP+2vₓ XF)/(√3 M).

This is a specified tree EFT with zero other auxiliary backgrounds. The hidden positive term cancels the negative constant on the slice. Its precision is an input. The gravitino mass parameter there is w. Sending w to zero requires removing the nilpotent sector or another regular completion. With X=Y=χ=0 the potential on the slice is |F|². The X tadpole coefficient of X plus conjugate is 2(vₓ−1)wF. A quartic stabilizer alone does not set it to zero. With vₓ=1 it vanishes on the slice. At the cold positive vacuum, displacing the relative amplitude b with S=(r₀+b)/2 and T=(r₀−b)/2 gives K₀=b² and V=2w²b²+O(b⁴) for r₀=f. Thus m_b=2w in this tree control. The negative-product F-flat orbit no longer has Kᵢ=0. This local calculation does not prove global stability.

For a vectorlike mass m(z) the two complex scalar eigenvalues in the universal case are

    |m(z)|²+a ± |h m(z)|,
    a=(1−3c)w²+(1−d)|F|²/M²,    h=(r−1)w .

The diagonal pieces follow from the exponential, the matter covariant derivative and the two inverse hidden metrics. The holomorphic coefficient has +2 from the two matter derivatives, −3 from supergravity and +r from Y. Hence **c=1/3 and d=r=vₓ=1** restore this quadratic match at both endpoints with w nonzero and no stabilizer tadpole. This is an explicit counterexample to a blanket tree-level impossibility. Lean and Z3 check the reduced conditions. They do not derive these coefficients from a UV symmetry. They are independent contact choices, and a visible gaugino mass can still enter via a Y-dependent gauge kinetic function. The [running test](bridge.md) is precisely where the construction becomes costly.
