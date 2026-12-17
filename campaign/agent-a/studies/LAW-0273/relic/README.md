# A neutralino can change the relic without changing the measured gap

In a split test with a 1130 GeV bino, the L-like yield expressed as Ωh² rises from **.11917 to .13306** assuming rapid interconversion. Solving two populations with one weak decay and its inverse gives .13315. The extra state remains about 11.2% of the *equilibrium population* at nominal freeze-out, even though its doublet fraction is only 7.20×10⁻⁷. Retuning the Yukawa norm to reproduce the original gap leaves the increase intact. This result conditions on a populated bath and stable lightest doublet after the heavier species decay.

[Protocol](design.md) · [Conversion extension](extension.md) · [Code](yields.py) · [Input kernel](parent.py) · [Log](yields.log). Run bash replay.sh with the study requirements. Inputs and the hard annihilation rates come from [LAW-0272](../../LAW-0272/dark/README.md). For gaugino conventions see [Martin, §§3.4 and 8.2](https://arxiv.org/pdf/hep-ph/9709356). All masses and temperatures below are GeV.

## Which portal?

A gauge singlet electromagnetic charge assignment does not imply mixing. With unbroken ordinary dark parity, an even bino cannot mix with an odd doublet. With parity acting on the supercharge, the bino and L fermions can both be odd and the scalar doublets even. The gauge vertex needs a neutral scalar expectation value or another interaction for mass mixing. Z3 checks these three sign choices only.

Take chiral doublets of hypercharges −1/2,+1/2 and neutral scalar VEVs +z/√2,−z/√2, z=.10. The two additional contributions to the electroweak scale leave v₀=√(246²−2z²). Opposite signs and equal magnitudes make the extra electroweak D densities cancel. This requires dropping extra flavor restrictions on the VEVs. The gauge vertex √2 g′ Y χ* ψ bino couples the symmetric combination A of the two neutral fermions to the bino with magnitude h=g′z/√2. Choose real signs so the bare A and bino masses are positive, with g′=.36. The antisymmetric combination has signed mass −m, m=1100. In the A,N,bino sector the real symmetric matrix is

    [m, u, h]
    [u, N, 0]
    [h, 0, m+d]

with u=yv₀/√2, N=9059.320649 and y=.02549897756. This is a decoupling limit of the two-Higgs aligned Yukawas with all other higgsinos, wino, sfermions and additional scalars heavy. Heavy-soft choices can spoil vacuum protection. The VEVs require independent scalar potential inputs. They may mix other neutral fermions and affect flavor, the order sector and running. Assume their effects decouple in this effective block. No exact supersymmetric spectrum or consistent full vacuum with these thresholds is claimed. In the unperturbed zero-VEV branch this gauge mixing vanishes.

The gap solves δ=u²/(N−m+δ)+h²/(d+δ). At d=30 it grows from 2.471779 to 2.493376 MeV. Using y=.0253873332 instead restores the gap at the same d and z. The charge splitting relative to the light state gains the same .02160 MeV at fixed loop correction. Track length alone has limited discrimination.

## Bath and rates

Use the parent constant g=86.25 radiation bath, extra energy fractions H0 or H1 from parent.py, and x=light mass/T. The control omits the bino and heavy scalar populations. Each neutral eigenstate contributes two degrees and projects onto A with probability |V_Ai|². Weight the four parent doublet annihilation rows and columns by these projections, retaining the antisymmetric and both charged states. This incoherent hard-rate approximation drops new mediator diagrams, mass dependence of amplitudes and coherent effects. The leading bino has no Abelian self gauge vertex. A positive contribution from light sfermions or Higgs mixing could move the result. Apply the parent first Born screened Sommerfeld factor with common vector screening and the thermal mass squared (3g₂²+g′²)T²/16 weighted by doublet fraction. The mixing VEVs and hard mass eigenvectors stay fixed. Near a level crossing the thermal treatment must be improved.

For chemical equilibrium combine Maxwell-Boltzmann weights and integrate dY/dln x=(s/H)〈σv〉(Yeq²−Y²) from x=14 through 500. Use the inverse-yield integral to infinity after equilibrium is negligible. Freeze-out here means Y=2Yeq. All yields are numerical. The benchmark passes the 10⁻⁴ relative solver tolerance check. The bare no-bino control reproduces the inherited .11655.

| M1 | Bino share at freeze-out | Ωh² under rapid conversion |
|---|---:|---:|
| 1110 | .1664 | .15172 |
| 1130 | .1116 | .13306 |
| 1160 | .0588 | .12421 |
| 1250 | .0076 | .11955 |

At 1130, the shifted release history gives .13904. Half to double vector screening gives .13372–.13227. Dropping wave and thermal terms gives .13003. Multiplying the annihilation rate by 1.1 or .9 gives .12135 and .14731. These are model stresses, without a posterior measure.

## Failure of the equilibrium assumption

The off-diagonal neutral weak current couples the A part of the bino-like state to the antisymmetric neutral doublet. Rephasing the negative mass gives a vector transition. In the small-release Fermi limit the neutrino current has coefficient 1/v² for P_L. Neglecting recoil and Pauli blocking, integrating the allowed vector spectrum E²(Δ−E)² from 0 to Δ gives Δ⁵/30. One flavor therefore gives Γ=G_F² |V_A,bino|² Δ⁵/(60π³), G_F=1/(√2 v²), Δ the bino-like eigenmass minus m. Arb encloses the isolated heavy-root shift and this expression, giving Γ/H=600.67 at T=m/27 for d=30. The estimate is a vacuum proxy with finite-Z and recoil errors. It is not applied beyond the Z threshold.

The exploratory two-population control keeps the bino separate. The L system stays chemically equilibrated internally. In dY/dln x add +(Γ/H)(K₁/K₂)(Y_b−Y_L Y_b,eq/Y_L,eq) for L and subtract it for the bino. Self annihilation uses each diagonal projection, and the cross loss is (s/H)〈σv〉_Lb(Y_L Y_b−Y_L,eq Y_b,eq) in each equation. Integrate to 1250 before using the L-only tail. The residual bino yield there is below 10⁻²² and rounded to zero in the log. The first shorter 500 cutoff failed for the smallest VEV. A large-argument Bessel asymptotic avoids tail quadrature overflow.

At z=.10 this gives .133154, changing to .133080 at four times the conversion width. At z=.01 it gives .25328 or .21993 when initialized in equilibrium at x=14 or 18. At z=.001 the one-channel calculation exceeds unity. Plasma scatterings, in-medium weak currents and the initial bino abundance then dominate the uncertainty. These failures expose a dependence on the assumed communications between the two populations.

If the gravitino is lighter and odd under the same parity, that symmetry alone cannot make the L fermion stable. Then the numbers above are would-be yields before gravitational decays. With one gravitino per decay and conserved entropy, multiply by m_gravitino/m_light for the nonthermal daughter contribution. A separate charge, accessible decay channels and the lifetime must be checked before adding a thermal gravitino component. The proper rates use background time and the densities use a supplied volume. A fundamental metric remains allowed.
