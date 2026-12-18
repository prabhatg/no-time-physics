# Which particles would an exact spin–charge symmetry require?

[Prediction](content-plan.md) after [B #632](https://github.com/prabhatg/no-time-physics/pull/632). **Conditional result.** Three additional left-handed singlets are the minimum for three families under the specified anomaly budget. A Majorana interpretation of the imposed 3 GeV state fails in the exact symmetry branch. Requiring three massive light Dirac neutrinos and a separate massive Dirac sterile state raises the minimum to five singlet Weyl fields in the bilinear model below.

## Three different obstructions

1. A free full Dirac covariance can have a positive reflection form. [Kikukawa and Usui](https://arxiv.org/abs/1005.3751) give a hypercubic free overlap result. The [D4 root result](spectrum.md) and [gauge counterexample](pulse.md) here use a different lattice and reflection test.
2. A single projected Weyl covariance asks a different question. [Lu and Shao](https://arxiv.org/abs/2611.20084) report a finite-spacing obstruction for free overlap Weyl fermions on the hypercubic lattice. Here is a conditional D4 check. For the free Wilson symbol the unit five-vector $(d,rW-\rho)/\sqrt{d^2+(rW-\rho)^2}$ maps its reciprocal torus into $S^4$. In the [one-zero range](../LAW-0296/rival.md) the south pole has just the origin as preimage, with invertible linearization. The degree has magnitude one. The usual rank-two projector $(1\pm\hat n\cdot\Gamma)/2$ pulls back the unit second Chern class up to sign (the equatorial clutching function is the unit quaternion on $S^3$). A putative reflection identifying this bundle with its conjugate over an orientation reversing reflection of the torus would give $k=-k$ for its integral second Chern class. Conjugation preserves $c_2$ and the base reflection reverses the integral. This is impossible. This argument rules out that identification. The torus topology alone proves no general positivity theorem. Other implementations would need their own reflection analysis.
3. The anomaly of an **internal** discrete symmetry constrains possible symmetric trivially gapped mirrors. It takes extra assumptions to apply it here. A sum of internal charges cannot fix the negative Dirac norm in the pulse test. Likewise, an anomaly-free multiplet need not have a positive lattice realization.

## What is supplied and what is checked

Use left-handed Weyl conventions throughout. Let $y=6Y$, $\ell=3(B-L)$ and $X=(5\ell-2y)/3=5(B-L)-4Y$. Supply the usual representations, including conjugation for right-handed fields.

| field | number | y | ℓ | X |
|---|---:|---:|---:|---:|
| Q | 6 | 1 | 1 | 1 |
| uᶜ | 3 | −4 | −1 | 1 |
| dᶜ | 3 | 2 | −1 | −3 |
| L | 2 | −3 | −3 | −3 |
| eᶜ | 1 | 6 | 3 | 1 |
| Nᶜ (optional) | 1 | 0 | 3 | 5 |

**Proved arithmetic** in [Orbit.lean](Orbit.lean). With fundamental quadratic indices scaled to one, color cubic gives $2-1-1=0$, color–color–y gives $2-4+2=0$, weak–weak–y gives $3-3=0$. Gravity–y gives $6-12+6-6+6=0$, and $y^3$ gives $6-192+24-54+216=0$. The four weak doublets pass the Witten parity count. All remain true without Nᶜ. The charge table and the count arithmetic are formalized. Representation assignments and anomaly formulae are inputs.

**External physics input.** Impose an exact, gaugeable $(\mathrm{Spin}\times\mathbb Z_4^X)/\mathbb Z_2$ symmetry with the square of its generator identified with fermion parity. Require consistency on the allowed twisted backgrounds, with no uncompensated inflow. Use the signed $\mathbb Z_{16}$ invariant with charge 1 contributing +1 and charge 3 contributing −1 modulo 16 for a left-handed field. See [García-Etxebarria and Montero, §4.3](https://arxiv.org/abs/1808.00009) and [Razamat and Tong](https://arxiv.org/abs/2009.05037). The bordism result is external. The obstruction concerns the five-dimensional anomaly, related to a Pin⁺ defect invariant. Its evaluation can depend on global structure and background. Changing a periodic sign on one flat box cannot remove the anomaly across all backgrounds. A gravity theory must specify the structures it sums over and account for this phase if it gauges this symmetry. A spin connection, a sign under a 2π rotation or a lattice alone does not impose X.

| content | 1 family mod 16 | 3 families mod 16 |
|---|---:|---:|
| ordinary 15 | 15 | 13 |
| with Nᶜ | 0 | 0 |

**Lean and Z3.** All six rows have $X=1\bmod4$. For $n$ extra charge-1 and $p$ charge-3 singlets the test is $45+n-p=0\bmod16$. The least total is three, uniquely $(3,0)$. The allocation $(3,0,0)$ among families also passes, so this is a total budget. Thirteen opposite charges pass too. A compensating sector of index +3 could instead repair the 45-field test, subject to constructing such a sector. A global anomalous symmetry need not be gaugeable and can require anomaly matching. Dropping the extra symmetry leaves the ordinary 15-field anomaly sums just checked. No universal multiple-of-16 rule follows for other symmetry classes.

## Mass and experimental consequences

The Higgs doublet H has $X=-2$. The Yukawa product LHNᶜ has charge $-3-2+5=0$. Both the Weinberg operator $(LH)^2$ and a single Nᶜ Majorana mass have charge 2 modulo four. After electroweak breaking combine the X transformation with a hypercharge transformation, giving the representative $5(B-L)$ that leaves the Higgs fixed. The selection rule on gauge-invariant operators survives. A charge-two condensate can admit the mass at the price of breaking this symmetry.

With three active neutral fields of charge −5, the invariant bilinear mass matrix connects the negative and positive charge classes. Four distinct nonzero Dirac masses require rank four, hence $3+p\ge4$ and $n\ge4$. Four positive and one negative singlet suffice. Use three nonzero light Yukawas and a vectorlike $(+5,-5)$ singlet pair with a separate 3 GeV mass. The net index is zero. Rank counting is analytical, the inequalities and residues are checked. With only three positive singlets, assigning one heavy Dirac mass would leave at most two light Dirac pairs. Neither their masses nor the family labels follow from anomaly cancellation.

* **Heavy neutral leptons.** Test mass, mixing and lepton-number signatures in the 1–5 GeV program (SHiP, NA62 beam dump and DUNE near detector, subject to production reach). The model permits zero active mixing, so it sets no positive lower bound on events. The 3 GeV number is imposed. A Dirac pair alone supplies no abundance or lifetime prediction.
* **Double beta decay.** In the exact branch with no compensating X charge, the ordinary neutrinoless ΔL=2 amplitude is zero. An established signal of that kind in LEGEND or KamLAND-Zen would reject this branch. A null result alone cannot select it. The alternative with broken X gives no rate here.
* **Strong dynamics.** [Mirror controls](mirror.md) show explicit positive gapped systems under imposed couplings. Confinement would require additional gauge dynamics and a scale. The gap in a neutral cell supplies neither a color string tension nor the scale of QCD.
