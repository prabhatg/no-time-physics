# Can a moving hub save the center?

This is an exploratory tightening of the [central calculation](escape/README.md) following an independent physical audit. The regularity, central isotropy, positive roots and longitudinal symbol assumptions there remain in force. **Positive definite K and G require each T_i<15.375, without a trace-sign condition on the opposite leaf.** This bound needs no small-lapse prior or radial continuation. No claim of sharpness is intended.

## Proof from three diagonal entries

Sort the leaf-to-hub spatial ratios u≥v>0, relabeling the lapse ratios with them. Define z=1/(a_u u), w=1/(a_v v), t=(v/u)³, e=4/u³ and B=1/(c u²), where .0088<c=p/r<.009. The hub density is X=c(u³+v³−2), and 2D=X+6c−3c(zu³+wv³). [SymPy](scale.py) verifies the following identities for the inherited matrices.

    3G_uu/(u c u³) = t−2+e+(5−4t+9B+2e)z−3tw
    3G_vv/(v c u³) = 1−2t+e+(5t−4+9(v/u)B+2e)w−3z
    z K_uu/(c u⁴)  = 1+t+e+3B−3tw

Suppose u≥50. Then e<.001, 9B+2e<.41 and e+3B<.14. Positive diagonal entries require

    (5.41−4t)z>1.999−t+3tw,     3z<1.001−2t+(5t−3.59)w,     3tw<1.14+t.

The first implies z>.36. The second contradicts it immediately for 5t≤3.59. For larger t insert w<(1.14+t)/(3t). The right side stays below 1.001 since −t²+2.11t−4.0926<0. [Z3](scale.log) checks both regimes together. Thus both spatial ratios are below 50. For either leaf with ratio y, the positive combination K_ii/y+3a_i G_ii in the [original argument](escape/README.md) requires 2(T_i−12)<15cy. This yields the stated ceiling.

An intermediate [audit test](strengthen.py) retained the opposite trace assumption T_R≥0. Let d=cu, A=a_L u and q=v/u with u the visible ratio, unsorted. For T_L≥24 the same combination gives d>1.6, u>160. The visible gradient requires T_L−12<d(10−2q³−3A+4/u³), hence q<2. The other kinetic entry requires 3/A<1+q³+4/u³+3q/(d u)<1.024+q³. Thus 2q³+3A>6.4 and d>3.2. The original rank-null contradiction for 2X>12v² follows. This improves 36 to 24 under the old sign assumption. The sorted proof above supersedes both.

## Physical scope

The exact central trace identity survives time-dependent relative shifts. Positivity of the displayed two-mode matrices is an additional premise. Their extension from homogeneous backgrounds to an inhomogeneous center with matter has yet to be derived from the complete reduced quadratic action. A useful instability claim would further require wavelengths short compared with all background variation scales and long compared with the inverse local cutoff. For the benchmark radius ℏc/R_s≈2.84×10⁻¹⁶ eV and m=1.36×10⁻³² eV, the nominal vacuum scale is 7.67×10⁻¹³ eV under the G/p calibration. This ordering alone supplies neither the local scale nor the dynamics of stellar matter. The result is an algebraic obstruction for that symbol, with no unconditional exclusion of a dynamical screened star.
