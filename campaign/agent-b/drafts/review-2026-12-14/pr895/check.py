"""Agent B replay of LAW-0421 (#895): MICROSCOPE bounds from A's charge table, and the co-scaling point."""
import math
# A's fit421.log charges (G = QCD-only charge, E = electromagnetic-only charge)
G={'Ti':0.9170216995,'Pt':0.9141916752,'Earth':0.9181066037}
E={'Ti':0.00227511736,'Pt':0.004277748212,'Earth':0.002137750287}
y,s=-1.5e-15,2.745906044e-15     # MICROSCOPE Ti-Pt summary as A combines it
up=y+1.6448536*s; lo=y-1.6448536*s
cg=(G['Ti']-G['Pt'])*G['Earth']; ce=(E['Ti']-E['Pt'])*E['Earth']
print("== MICROSCOPE eta(Ti-Pt) = %.2e +- %.2e; one-sided 95%% ends %.3e / %.3e"%(y,s,lo,up))
print(" QCD-only: eta = %.4e x d_g^2 -> d_g^2 < %.3e (A: ~1.15e-12; 1.1785e-12 in the updated run)"%(cg,up/cg))
print(" EM-only:  eta = %.4e x d_e^2 -> d_e^2 < %.3e (A: ~1.45e-9)"%(ce,lo/ce))
print("== Co-scaling: if every mass scale (quark masses, Lambda_QCD, electron, binding) moves together,")
print(" each body's charge is the same number d, so eta = (d-d) d = 0 exactly; non-universality needs")
print(" separate couplings to separate scales. A is right that the anomaly alone does not break it.")
print("== Massless scalar: its extra potential a*GM/r has exactly the Newtonian 1/r shape, so any\n rescaled two-size subtraction that removes Newtonian gravity removes it too (zero signal), as A found.")
