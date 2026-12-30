# Independent inertia audit · Test the model without fitting its speed

I used the [gate](gate.md) and an independent [calculation](masscheck.py) before seeing the lead scores. [Output](masscheck.log). Densities below are absolute carrier densities in $10^{12}\,\mathrm{cm}^{-2}$. Masses are in units of the free electron mass $m_0$. The approximate digitization and stress tests are exploratory.

## Which mass was measured?

[Zou, Hong and Zhu, pp. 2–4, Figs. 2–3](https://arxiv.org/pdf/1103.1663#page=2) fit temperature and field dependence of Shubnikov–de Haas (SdH) oscillations. For a circular orbit with fourfold degeneracy, $p_F=\hbar\sqrt{\pi |n|}$ using physical density. The orbit mass is $m_c=p_F/|\partial_p E|_{p_F}$. Applying this to the two low bands $\pm(\sqrt{g^2+v^2p^2}-g)$ gives

$$
m_c^2=g^2/v^4+\pi\hbar^2 |n|/v^2.
$$

The effective low-momentum mass $g/v^2$ is the zero-density extrapolation. Except at that limit, the measured quantity differs from the inverse longitudinal curvature. The energy offset does not affect the derivative. Bilayer graphene has more than two sublattice amplitudes. The reduced dispersion tests the shape of the low bands. It supplies no pair of physical scattering poles, no escape half-width and no evidence for a universal mass scale.

**Primary comparison.** Common g and v force equal masses at matched absolute density. The authors report a hole/electron mass ratio about 1.2–1.3 over the studied range .7–4.1. The elevated ratio directly contradicts this prediction. The range describes the trend, not a confidence interval. The reported fit uncertainty varies from .0001 to .0015 as density falls. There is no complete covariance or paired numerical table here. No discovery probability from the ratio.

Using the fixed $g=.195$ eV and $v=10^6$ m/s gives $m_c(0)=.034297$. The first two rows use printed mass examples in sample A. They refer to **different** densities and cannot be divided to test symmetry.

| Sample A | n | Measured or read | Fixed symmetric | Reduced asymmetric |
|---|---:|---:|---:|---:|
| Electron, Fig. 2c | 3.26 | .041 | .05049 | .03978 |
| Hole, Fig. 2c | .89 | .036 | .03938 | .03897 |
| Hole, Fig. 3a, approximate | 3.34 | .0508 | .05080 | .04977 |

## Near-pair check robust to a common recalibration

Choose the filled black square nearest the printed high-density electron in the same sample. On the 1224 × 1584 raster of [PDF p. 4](https://arxiv.org/pdf/1103.1663#page=4), with origin at the upper left, x=748 and 986 mark densities 0 and 4. The y positions 157.5 and 292.5 mark masses .05 and .03. Read the center near (946.5,152). This gives $n_h\simeq3.336$ and $m_h\simeq.0508$. The fixed model expects a density correction .00032, leaving a gap about .00950. This is an estimate from the figure, with a line crossing the marker.

For *any* common positive g and v and $n_h\ge n_e$, the linear mass-squared law implies $m_h/m_e\le\sqrt{n_h/n_e}$. The central ratio 1.239 would require a density ratio at least 1.536. Pad both coordinates by three pixels in total for marker and axis reading, increase the printed electron mass by .0005 and decrease its density by .005. Then the upper model ratio R is 1.0200. The adverse gap $m_h-Rm_e$ is still .00804. If .0015 is a valid Gaussian standard-error ceiling for each mass and only those errors apply, the standard deviation of this difference cannot exceed $(1+R).0015=.00303$ even with adverse correlation. The resulting 2.65 errors clear the two-sided .05/3 threshold 2.394 (nominal p envelope .0080). The margin disappears at eight pixels, or with individual errors around .00166 at the three-pixel pad. This is a conditional sensitivity check. Neither the error distribution nor all density and background systematics were established. The selection of this pair followed inspection of the paper.

## A conventional escape

In their Eq. 2 set $\gamma_3=V=0$ and choose real in-plane coupling by rotation. Layer-even and layer-odd combinations give two $2\times2$ blocks. For electron $s=+1$ or hole $s=-1$, substitute

$$
g_s=(\gamma_1-s\Delta)/2,\qquad v_s=v_F(1+s v_4),\qquad v_F=3\gamma_0 a/(2\hbar).
$$

Use their sample A parameters $\gamma_1=.40$ eV, $\Delta=.018$ eV, $\gamma_0=3.419$ eV, $a=1.42$ Å, $v_4=.063$. The last hopping ratio and in-plane energy were inferred using these data. The reduced comparator gives 1.244 at n=3.26. It demonstrates how established asymmetric couplings can account for the sign and size. It is not an independent forecast or an exact reconstruction of the full screened fit. Numerical derivatives at two resolutions verify the analytic masses.

At low density this reduction overestimates the printed hole example. Zou et al. discuss a possible many-body suppression and the tension with independent infrared estimates of $\gamma_1$. [Li et al., p. 2](https://arxiv.org/pdf/1611.00414#page=2) find a steep hole-mass drop below .6 and identify disorder-induced density inhomogeneity as important. This cautions against extrapolation to zero density. Their low-density regime lies below the high-density comparison above. SdH mass, cyclotron-resonance response, and the elastic scattering lifetime are different measurements. Identifying any extracted disorder width with the proposed one-port escape rate would add a new physical postulate.
