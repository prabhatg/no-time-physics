from tube import setup,calc,A
for coef,order in [('0.5',12),('2',12),('1',14),('1 +/- 0.001',12),('1 +/- 0.01',12)]:
    setup(A(coef))
    for args in [('5.43157422','9.34353e-7','-3.65333e-9','8.23e-8'),('20','6.89038e-8','-7.438e-11','2.24e-8')]:
        print('test',coef,args[0],order,flush=True)
        try:
            calc(*args,order)
        except AssertionError as err:
            print('inconclusive at tube.py line',err.__traceback__.tb_next.tb_lineno)
        else:print('certified')
# A single +/- 1% box was too wide. Validate all four closed subintervals.
for j in [-3,-1,1,3]:
    setup(A(1)+A(j)/400+A(0,1)/400)
    print('subdivision center = 1 +',j,'/400, radius 1/400')
    calc('5.43157422','9.34353e-7','-3.65333e-9','8.23e-8')
    calc('20','6.89038e-8','-7.438e-11','2.24e-8')
