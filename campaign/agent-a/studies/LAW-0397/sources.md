# Hamiltonian conventions and open geometry

## Which J?

In [Joshi et al., Nature 624, 539–544 (2023), Fig. 1a](https://www.nature.com/articles/s41586-023-06768-0/figures/1) the printed Hamiltonian is $H=J\sum_{j=1}^{50}(S^x_j S^x_{j+1}+S^y_j S^y_{j+1}+\Delta S^z_j S^z_{j+1})=\sum_j h_j$, with open ends. The [authors’ full methods, Appendix D, Eq. D2](https://arxiv.org/pdf/2306.00057#page=9), print “$\hat h_j=\frac{J}{2}(\hat S_j^+\hat S_{j+1}^-+\mathrm{H.c.})+\Delta\hat S_j^z\hat S_{j+1}^z$”. The ladder-pair sum is twice the planar spin bilinear. The factor 1/2 cancels. Eq. D2 writes the longitudinal coefficient as Δ while the main Eq. 3 gives JΔ. These agree at J=Δ=1. The [Nature supplement](https://static-content.springer.com/esm/art%3A10.1038%2Fs41586-023-06768-0/MediaObjects/41586_2023_6768_MOESM1_ESM.pdf), Fig. 3, uses the isotropic J = Δ = 1 convention. Thus $S=\sigma/2$ and each spin bilinear has coefficient $J$. At Δ=1, $v=\pi Ja/(2\hbar)$ in the target's scaling limit ([Eq. 28](https://arxiv.org/pdf/1807.01322)). In site and exchange units the ideal slope against geometric length is $\theta/(\hbar v/Ja)=4$. This is a statement about the target, conditional on an energy scale. One cannot identify it with the speed of the variational preparation circuit.

[Kokail et al., Nature Physics 17, 936–942 (2021)](https://doi.org/10.1038/s41567-021-01260-w), [supplement A, Decoherence during time evolution, Eq. A2](https://static-content.springer.com/esm/art%3A10.1038%2Fs41567-021-01260-w/MediaObjects/41567_2021_1260_MOESM1_ESM.pdf), use $H_{XY}/\hbar=\sum_{i<j}J_{ij}(\sigma^+_i\sigma^-_j+\mathrm{h.c.})+B\sum_i\sigma^z_i$, “with $J_{ij}\sim 1/|i-j|^\gamma$ and $\gamma\approx1.24$.” This $J_{ij}$ is an exchange angular frequency. In spin notation it multiplies twice $S^x_iS^x_j+S^y_iS^y_j$. A nearest-neighbor half-filled XX control has $v_F=2|J|a$ in this convention. Their measured long-range quench provides no single XXX vacuum speed. The long-range Ising ground-state check in [Fig. 2](https://arxiv.org/pdf/2009.09000#page=3) is simulated.

## What is the interval?

The Nature Joshi supplement, Sec. II Eq. 10, and the data postprocessing in [Appendix E](https://arxiv.org/pdf/2306.00057) prescribe the local spin-flip twirl $\rho_A\mapsto(\rho_A+X_A\rho_AX_A)/2$, where $X_A$ flips all spins in A. At odd N=51 compare a ground-state doublet mixed in equal proportions. A pure symmetry eigenstate obtained by coherent superposition need not give the same finite-size entropy. Spin scalar bond correlations are identical for the two partners.

[Figure 2](https://www.nature.com/articles/s41586-023-06768-0/figures/2) and the [released archive](https://doi.org/10.5281/zenodo.8279583) specify local-fit sizes through 12. For the bulk profile the left zero is at 17, so the 1-based spins are 18 through 17+L. The four-spin right-edge example ends on bond 50, confirming the index convention. The endpoints represent cuts. Figure 1c says central 27 ions, enough for 16 contiguous L=12 cuts, while the arrays and the [review reply](https://static-content.springer.com/esm/art%3A10.1038%2Fs41586-023-06768-0/MediaObjects/41586_2023_6768_MOESM2_ESM.pdf) give 17 profiles. Preserve that discrepancy. The exact Figure 1 window labels are ambiguous. Use the range of plausible central windows and avoid treating overlaps as independent. The Figure 2 coefficient bars supply neither a full covariance nor a calibration of inversion bias.

## Open-chain profile

[Tonni and Trezzi (2026), Eqs. 2.9, 2.11 and 2.22](https://arxiv.org/abs/2509.22182) give the finite-segment massless Dirac result. Set segment length N in sites, endpoints c=17, d=17+L and bond x=c+j. With $w(y)=\tan(\pi y/(2N)), A=w(c), B=w(d), X=w(x)$, the local length is

$$
f(x)=\frac{(B^2-X^2)(X^2-A^2)}{2(B-A)(AB+X^2) w'(x)}.
$$

This follows by unfolding the segment, mapping to the half-line, and including the inverse Jacobian. It tends to unit slope magnitude near either cut. Even the Dirac result contains a bilocal operator for a detached interval. This local piece is a geometric benchmark only. XXX ground-state tomography fits an interacting finite lattice with possible nonlocal terms, parity oscillations and inversion error.
