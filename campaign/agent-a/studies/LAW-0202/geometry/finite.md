# Independent graph cross-check

After the finite Hessian and refinement tests, build the actual nonlinear coordinate mesh and check it against linear response. Freeze L=8, a=m=1, amplitude 1/128, radial waves one and two, whole and half registration. Use an independent matrix series. Require the inferred A and B to agree with the Hessians to 1%, after removing the shear potential with constant-field controls. Retain all residuals. Verify the volume count and transmission weights separately.
