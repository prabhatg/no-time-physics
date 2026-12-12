from math import sqrt
# source amplitudes, momenta, signed second mode, scalar mass slope, gauge slope
s=sqrt(3)
cases={
'vacuum':(0,0,0,0,2,s,s),
'A':(.026,0,-.65,0,2,s,s),
'B':(0,.012,0,-.92,2,s,s),
'like':(.026,.012,-.65,-.92,2,s,s),
'unlike':(.026,.012,-.65,-.92,-2,s,s),
'wide':(.016,.008,-.40,-.45,-2,s,s),
'out':(.026,.012,.65,.92,-2,s,s),
'strong':(.037,.017,-.65,-.92,-2,s,s),
'fixed':(.026,.012,-.65,-.92,-2,0,0),
'split':(.026,.012,-.65,-.92,-2,s,0),
'weak':(.0026,.0012,-.65,-.92,-2,s,s)}
