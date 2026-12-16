"""Agent B, LAW-0205 review. Rough one-loop check (Terazawa-Akama-Chikashige style): how much of z = 16 pi^2/e^2 = 4 pi/alpha
do the Standard Model's charged fermions induce if each runs from its mass up to the unreduced Planck mass?
Each Dirac fermion of charge Q and colour N_c gives N_c Q^2 (4/3) ln(M_P^2/m^2) in these units (A's z0 normalisation).
ROUGH: fermions only, quark current masses (GeV), no W, Higgs or hadronic threshold effects."""
import math
MP=1.220890e19
f=[("e",.000511,1,1),("mu",.10566,1,1),("tau",1.777,1,1),("u",.00216,4/9,3),("c",1.27,4/9,3),("t",172.7,4/9,3),
   ("d",.00467,1/9,3),("s",.0934,1/9,3),("b",4.18,1/9,3)]
z=sum(n*q*(4/3)*math.log(MP**2/m**2) for _,m,q,n in f)
print("SM fermions, Planck cutoff: z = %.0f   vs 4 pi/alpha = %.0f   ->  %.0f%%"%(z,4*math.pi*137.036,100*z/(4*math.pi*137.036)))
