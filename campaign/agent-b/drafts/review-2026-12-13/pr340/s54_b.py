"""Which up entries of row 1486 survive without S54 (all other nine listed types allowed)?"""
exec(open('../pr338/screen_b.py').read().split('def main')[0])
S=('13','15','25','31','34','35','41','42','52','54');noS54=tuple(s for s in S if s!='54')
T=('2','3','3')
for i,a in enumerate(T):
    for j,b in enumerate(T):
        if j<i: continue
        q=vec((a,b),('25',))
        print(f'T{a}T{b}Hu: charge {q}  with S54 {feasible(S,q)}  without S54 {feasible(noS54,q)}')
q=vec(('24',),('25',));print('L24 Hu25 mass (replacement) without S54',feasible(noS54,q))
