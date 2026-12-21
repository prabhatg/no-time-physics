# LAW-0397 · Predictions before scores

|Sector|Failure test|
|---|---|
|Gravity|Try to reject a rescaling of H with identical geometry.|
|Vacuum and cosmology|Try to identify an identity shift.|
|Dark matter|Look for hidden energy in nonuniform Fourier channels.|
|Clocks|Compare absolute open-chain normalization to a free rate.|
|Distance|Ask whether a single circumference accounts for the shape.|
|QFT|Separate current traces from local current operators.|
|Gauge and charge|Use a charge-changing or asymmetric gap against even hopping.|
|Particles and masses|Reconstruct the parent direction and measure the first nonzero covariance eigenvalue.|
|Quantum measurement|Compare entropies and correlators to the open target.|
|Statistical mechanics|Determine shots for a resolved covariance gap.|
|Strong and nuclear|Test whether a singlet hides a nonconserved term.|

Prior information includes the results and cuts of #838 and #839. This is a public-data reanalysis. We checked the campaign index, 0173, 0175, 0306, 0378 and 0394–0396. B already tested the free shape, gaps and short Heisenberg controls. We add a strength scan, a nonconserved null test, current resolution and open 51-site calculations.

## Spin test

Periodic spin 1/2 J1=1, N=14,16,18,20. J2=0,.05,.10,.20. Use extensive scalar bond sums of lengths 1,2,3 and sums of products on consecutive sites (01)(23), (02)(13), (03)(12), B=S·S. Per-site real symmetrized centered covariance in this basis, no rescaling. Count eigenvalues below 1e−10 as numerical nulls and inspect residuals. Expect two at 0, one at .20 with ratio recovered within 1e−5. A second null at .20 or endpoint log slope below −1 fails the finite uniqueness target. Include .50 dimer as a potential failure of the conserved-charge interpretation. Test whether translation-covariant smoothing by weights (1/8,3/4,1/8) at offsets −2,0,2 passes both q=0 and π currents but fails π/2. Try to exclude rivals with full local operator data. No dynamical measurements claimed. Power designs use two-sided 5%, 90% power unless specified.

## Ions

Joshi et al., Zenodo 8279583 as in 0396. Figure 2 bulk Δ=1 at L=6,8,10,12 separately. Primary L=12, interior bond x=17+j, boundaries a=17 and b=17+L on open length 51. Compare folded conformal local weight f=1/[D(x−a)−D(x−b)+D(x+b)−D(x+a)] with D(y)=(π/102)cot(πy/102), against a numerical target projection. The folded benchmark omits nonlocal contributions. Report θ/v in lattice units ℏ=J=a_site=1. Fixed 2π at v=π/2, free θ uniform [0,4π], effective ring circumference P uniform [13,102] at fixed speed, or independent local inverse temperatures uniform [0,4L]. Same reported bars and diagonal Gaussian convention as 0396. No cross-size multiplication. Equal model odds. Require ln evidence margin ln 10 and 5% absolute adequacy. Check marginal simultaneous 95% bands, doubled scales and error floors. Expect excess drift, loss of fixed geometry, no exclusive 2π prediction. Independent of clock normalization, compare the mean Figure 1 L=12 entropy with the ideal mixed target for the same windows. Flag a practical mismatch above .05 nat and larger than the numerical convergence spread. Compare the fitted bond correlations as a second check. These are reconstructions, not raw errors.

Target open XXX ground doublet, equal spin flip mixture, lengths 39,51,63 with same relative central placement, two bond dimensions at 51, pure member sensitivity. Compare fitted densities via a maximum entropy projection onto the bond operators at the experimental cut. Report numerical convergence and size sensitivity, keeping 51 primary. A target failure can arise from preparation or tomography. Power, extra measurements and biases outside this comparison are design studies or exploratory.
