mn,mp=939.56542,938.27209
c=28/79
print("Planck ratio 0.1200/0.02237 =",0.1200/0.02237)
u=mn/mp
print("bulk equilibrium max R = (m_n/m_p)(79/28) =",u/c)
print("stability window m0: m_n/2 =",mn/2," (m_n/2)sqrt(3/2) =",mn/2*(1.5)**0.5," pair threshold 2*m0max =",mn*(1.5)**0.5/1000,"GeV")
for R in (5.26,5.36,5.46):
    r=(c*R/u-1)/(R/u-1); print("reversal needed for R=%.2f: r=%.6f"%(R,r))
r=103/500; print("103/500 -> R =",u*(1-r)/(c-r))
print("energy released when a ball absorbs one nucleon (reverse event, bulk max e=m_n/2): ~ m_N + 2e =",(mp+mn)/1000,"GeV")
