# Cold charge, reversible exchange and a sharp instability

[Pre-score protocol](plan.md) · [Modes](modes/README.md) · [Full rolling test](rolling/README.md) · [Gauge audit](gauge/README.md) · [Optics](optics/README.md)

Take signature −+++, four-dimensional Einstein gravity with reduced Planck mass M (equivalently conserved U with zero residual constant), minimal Standard Model spectators, and

    ℒ = −[(∂s)²+(∂R)²+R²(∂θ)²]/2 − V,
    V = λ(s²−v²)²/4 + (m²+g²s²)R²/2 + hR⁴/4.

The canonical matter Hamiltonian is nonnegative. The neutral field s and charged field χ=R exp(iθ)/√2 have ordinary hyperbolic principal parts. This is a classical action. The U(1) is global. It does not supply the electromagnetic charge or a quantum state. The Noether density is n=R²θ̇, with a³n constant on a homogeneous orbit. Allocate the portal energy to χ. Then

    ∇μ Tχ^{μν}=−g²s R² ∂^νs=−∇μ Ts^{μν},
    ρ̇χ+3H(ρχ+pχ)=g²s R² ṡ .

Spatial gradients carry recoil. Reversing the roll reverses the transfer. The vacuum energy at s=0 is B=λv⁴/4 above the true minimum. Changing the stress split moves the exchange term but leaves total focusing invariant. The charge, couplings, displacement and geometry are inputs. There is no order derivation of their values.

## Stable tracking forces hot matter

Ignore expansion over a cycle and ask first about homogeneous, circular equilibria at fixed n. Put X=R², Xc=λv²/g². Minimize n²/(2X)+V. For X≥Xc the neutral minimum is s=0. Below Xc it has s²=v²−g²X/λ. The effective quartic there is h−g⁴/λ. Even with radial and phase recoil a negative value gives an exponentially growing band at arbitrarily long, nonzero wavelengths on the interior broken branch, by the exact [three-mode determinant](modes/README.md). Therefore demand h≥g⁴/λ for local stability in arbitrarily large static boxes. This is a necessary condition for that test, stronger than survival for one Hubble time.

Let Q=hXc/m², nc=mXc√(1+Q), r=n₀/nc, D=mn₀. Then hXc²≥4B gives

    Q ≥ (4B/D) r √(1+Q) ≥ 7/5

at B=.70, D=.25, r≥1/8. On the symmetric branch the circular charge obeys n=X√(m²+hX). At recombination x=X/Xc therefore satisfies x²(1+Qx)=Z²(1+Q), Z=1091³r. Thus x≥Z^(2/3)≥1091²/4 and U=hX/m²>400000. Excluding the offset B,

    pχ/ρχ = U/(4+3U) > .333,
    ρχ/(mn) = (1+3U/4)/√(1+U) > 470.

[Lean](Budget.lean) checks the inequalities from the stability budget and charge equation, including the two final bounds. Z3 checks the reduced impossibility and controls. Equality in the quartic threshold still fails. For general r with Z≥1 the same argument gives U≥(4B/D)1091²r^(5/3). Requiring pressure fraction ≤.01 needs U≤4/97. This excludes an interval of earlier transitions as well. No BBN or distance simulation can rescue a failure of the prescribed cold gate on this branch. This is an energy comparison at the measured redshift scale, without keeping the old expansion history when matter becomes hot.

## If attraction wins, where does the energy go?

For 0<h<g⁴/λ allow macroscopic phase separation at fixed total charge, neglect gravity, boundaries and surface cost. Write Y=√(4B/h)>Xc, μ²=m²+hY. On the symmetric branch the energy minus μn is

    (n−μX)²/(2X)+h(X−Y)²/4 .

Lean checks this tangent identity. The broken branch lowers the expression by B(1−X/Xc)². For y=Y/Xc>1 and x=X/Xc in (0,1], the difference of the potential terms divided by B is (1−x/y)²−(1−x)²>0 (Z3). At X=0 allow only n=0. Thus the empty true vacuum and a dense phase at X=Y,n=μY saturate a global lower bound. Below mean density μY the bulk mixture has energy μ times the mean density and **zero pressure**. The false vacuum no longer supplies homogeneous acceleration. At h=0 localizing into progressively higher density at s=0 takes energy per charge down to the infimum m without a finite preferred density. Gradient and surface energies, gravity and finite formation time can prevent reaching either ideal limit.

## Surviving rivals and predictions

* The growing band need not fit the box. At unit m,g,λ,v, h=0 and X=.5 it ends at k=.786151…, below the first mode in a periodic 2π box. A rescaling of v,g,λ at fixed B,Xc and m,h leaves equilibrium calibration intact and can slow the growth arbitrarily. A stationary Hessian does not date the transition.
* The [five homogeneous starts](rolling/README.md) keep the fast charged field, metric constraint and neutral roll. At the same initial displacement, changing √λv/H⋆ from 2 to 60 moves ż/H⋆ at z=1 from +.23901 to −.11065. All five fail the backward a=10⁻⁹ expansion screen. This specific failure is sensitive to early preparation. No probability distribution over phases or masses has been assumed.
* A rigid background can hide a gauge instability. A mobile cold neutralizer leaves a growing mode. Even a costly stiff neutralizer that succeeds at k/m=.001 fails at .020 in the [finite-wavelength challenge](gauge/README.md).
* In an independently calibrated stable local circle at the old k/π=2.860593306, two constructed perturbations match initial linear stress and terminal charge and metric. Timelike focusing is ±.658986 in units εF⁴/(2M²). The photon frequency contrast is ∓.00242551 in εF²/M². The [optical calculation](optics/README.md) engineers this new degeneracy. The parent de Sitter tail is not assumed to survive a changed action. These probes can distinguish the preparations.
