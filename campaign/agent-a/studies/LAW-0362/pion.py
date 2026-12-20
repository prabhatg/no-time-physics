"""Published inputs. Conservative sensitivity ranges, not joint likelihoods."""
from math import sqrt
hbarc = .1973269804  # GeV fm
k = 6*hbarc**2

def display(name,*vals):
    print(name,*('%.8f'%x for x in vals))

def box(x,s):
    return x-2*s, x, x+2*s

# Colangelo et al. quote .004 as total. Retain even the wider planned sum.
vector=box(.429,.001+.004)
vlat=box(.42,.02)
display('charge squared radius, planned box and central',*vector)
display('charge squared radius, physical lattice',*vlat)
display('effective vector pole if monopole GeV',*(sqrt(k/t) for t in vector[::-1]))
for name,M,d in [('TMD input',1.275,.020),('lattice fit at 170',1.24,.03),('matched at 140',1.270,.040)]:
    a=tuple(k/r**2 for r in box(M,d)[::-1])
    display(name+' squared radius',*a)
    display(name+' A over F squared radii',*(x/y for x,y in zip(a,vector[::-1])))
    display(name+' deficit fm^2',*(x-y for x,y in zip(vector,a[::-1])))
    display(name+' slope of A(-Q2)/F(-Q2) wrt Q2, GeV^-2',
            *((x-y)/k for x,y in zip(vector,a[::-1])))
    assert a[-1]<min(vlat[0],vector[0])
# Distinguish re-evaluation of the printed L12 slope from taking quoted matched mass
display('NLO with illustrative f_pi=.093 and -L12=.0022(1)',
        *(2*k*r/.093**2 for r in box(.0022,.0001)))
# threshold: phase = a x^(2l+1)+(b-a/2)x^(2l+3)+... ; x=k/m_pi
P=box(.0381,.0009);B=box(.00537,.00014);D=box(.00178,.00003)
display('relative phase modulo pi coefficient x^3',*(-a for a in P[::-1]))
display('relative phase modulo pi coefficient x^5',*(d-b+a/2 for d,b,a in zip(D,B[::-1],P)))
display('interference minimum squared error leading x^6',*(a*a for a in P))
# Exploratory map of the cut plane, using physical charged-pion mass in GeV.
from math import exp,pi
t0=4*.13957039**2
for case,rvec in [('dispersive',vector),('lattice',vlat)]:
    d=(min(rvec)-k/(1.270-.080)**2)/k
    slope=4*t0*d
    L=pi*slope/2
    M=(slope+sqrt(slope*slope+4))/2
    # Blaschke quotient with opposite real zeros at b and -b
    b=(-slope+sqrt(slope*slope+16))/4
    assert abs(2*(b-1/b)+slope)<1e-12
    for n in range(100):
        z=complex(0,1)**(n/25)
        fact=((b-z)/(1-b*z))/((b+z)/(1+b*z))
        assert abs(abs(fact)-1)<1e-12
    display(case+' adverse d,abs(hprime),L,lower,upper,Schwarz rate lower,b',
            d,slope,L,exp(-L),exp(L),M*M,b)
