# Two ways through the obstruction

[Primary result](theorem.md) · [Kinetic switch](exit.py) · [Switch results](exit.log) · [Pressure redesign](shift.py) · [Results](shift.log) · [Second evolution](independent.py)

These are deterministic existence tests within toy histories. The reported target is the cold abundance inferred from the parent 140 GeV projection assuming subsequent adiabatic transfer. The cases fit additional inputs after identifying the obstruction. They do not select a preferred initial state.

## 1. Change the stress before thermalization

Keep the baseline trace from 10 TeV down. Invert the zero-angle member of the terminal unit ellipse to the hot boundary. Immediately before thermalization take a dominating component with P=ρ, as for a homogeneous scalar with only kinetic energy. Match total density, Y and V at fixed scale factor. The expanding constraint makes h continuous. For backward expansion ℓ solve

    r=r_R exp(6ℓ),     F=−2r,     Ẏ=−V/h,     V̇=3V+(2r+Y)/h.

Stop at V=0. Reverse from rest and verify the desired output. This introduces a kinetic reservoir and assumes sudden conversion into a thermal bath with no surface impulse. The width and initial displacement are selected separately for each mass.

| m in meV | Initial Y | Width in e-folds | Cold ratio | Width ×.999 | Width ×1.001 |
|---|---:|---:|---:|---:|---:|
| 5.43157422 | .00198131 | .00127842 | 1.0000 | 10.10 | 11.11 |
| 20 | .000649516 | .000500708 | 1.0000 | .331 | 6.44 |

Width changes hold the final radiation density and initial displacement fixed, so the earlier kinetic density changes. The strong sensitivity at fixed displacement does not imply a probability without a measure on preparations. A natural duration, conversion mechanism and primordial perturbation spectrum are missing. The [isocurvature study](iso/README.md) shows why one cannot freely borrow high-scale scalar fluctuations or an exactly stationary vacuum exit.

## 2. Keep positive trace and change the interior pressure curve

Keep the same density, pressure and derivatives in neighborhoods of 170 GeV and 10 TeV. Let W(t)=(35/32)(1−t²)³ for |t|<1 and zero elsewhere. Its integral is one. For W_{c,w}=W((x−c)/w)/w, x=ln(T/170 GeV), add

    δf=Σ Aᵢ [W_{cᵢ,.145}−W_{.29,.26}],     δp=∫₀ˣδf,
    δe=3δp+δf,     δg=4δf+dδf/dx.

Here f=Θ/T⁴, p=P/T⁴, e=ρ/T⁴, g=T⁻⁴ dΘ/dx. This preserves dp/dx=f and all endpoint thermodynamics. Two independent shape changes can control two scalar quadratures. Search 33 candidate centers by a linear response at area .0005, choose a positive pair of minimum linear area, then solve the full nonlinear boundary problem. The terminal phase is fixed to zero. These are two different fitted hypotheses. No single modified equation of state is inferred.

| m in meV | Centers | Areas | Max density shift | Max entropy shift | Forward cold ratio from Y=V=0 |
|---|---|---|---:|---:|---:|
| 5.43157422 | 1.45, 1.55 | .02020914, .01722600 | .643% | .537% | 1.000002 |
| 20 | 2.05, 2.15 | .00740606, .01539533 | .392% | .327% | 1.000000 |

The 10,001-point screen gives positive trace with .328<c_s²<.337 in both cases. The [second calculation](independent.log) uses rounded areas, evolves curvature through h instead of V and recovers .999999 and 1.000001. It shares the pressure functions and does not independently validate the physical interpolation. Rescaling the two areas together by ±.1% gives .664 and 1.945 at 5.43 meV and .577 and 1.832 at 20 meV. Small changes in density are not small relative changes of the trace. A microscopic calculation should check the trace near 725–801 GeV and 1321–1460 GeV and the compensation near 227 GeV. This rival obeys different equations below the 10 TeV boundary, so it evades the entry calculation, leaving the mathematical barrier intact.

An [independent lower-temperature attack](qcd/README.md) also fits an extra phase-dependent pressure component. Its 20 meV example reaches a late amplitude near one at unchanged thermal anchors, starting from the unseeded parent 140 GeV solution. The anchor interpolation has a negative trace pocket between 10 and 20 GeV. This separate toy case illustrates sensitivity to derivatives. It is not joined to either of the two high-temperature remedies above. The parent smooth-history result remains conditional on the absence of such structure.
