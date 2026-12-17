# check A's k=4 table: T*(1-4(1-u)^2) should approach a finite limit as u->.5
rows=[(.90,.32078),(.75,1.11375),(.55,9.20711),(.501,501.69),(.500001,502503)]
for u,T in rows: print(u, T, "T*den=%.5f"%(T*(1-4*(1-u)**2)))
print("Cassini gamma-1=(2.1+-2.3)e-5 allows 1-gamma<=2.5e-5 at 2 sigma; A bound 1-gamma<=1/T makes T>=4e4 sufficient (not necessary)")
