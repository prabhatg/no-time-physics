from charts import *
def homog(g,piv):
    if not piv:return g
    terms=s.Poly(g,V).terms()
    H=wt[[V.index(x) for x in piv],:].T
    Z=[]
    for m,c in terms:
        d=wt.T*(s.Matrix(terms[0][0])-s.Matrix(m))
        e=H.gauss_jordan_solve(d)[0]
        assert all(t.is_Integer for t in e),(g,e,piv)
        Z.append(list(e))
    shift=list(map(min,zip(*Z)))
    return sum(c*s.prod(u**a for u,a in zip(V,m))*s.prod(u**(w-j) for u,w,j in zip(piv,e,shift)) for (m,c),e in zip(terms,Z))
def gather():
    for n in range(64):
        text=Path('slices/'+str(n)).read_text()
        sub=chart(n);piv=[u for u in sub if sub[u]]
        for j,block in enumerate(text.split('COMP\n')[1:]):
            dim=int(block.splitlines()[0])
            gens=[u for u in sub if not sub[u]]
            for line in block.splitlines()[1:]:
                if not line.startswith('J['):continue
                g=s.sympify(line.split('=')[1].replace('^','**'))
                if g:gens.append(homog(g,piv))
            yield str(n)+'-'+str(j+1),dim+len(piv)+10,gens,piv
def script():
    head='LIB "primdec.lib";ring R=0,('+','.join(map(str,V))+'),dp;option(redSB);\n'
    head+='ideal I='+','.join(form(s.expand(6*W.diff(u))) for u in V)+';\n'
    head+='list L;ideal J;int i,j;int h;poly z;\n'
    for k,(name,dim,gens,piv) in enumerate(gather(),1):
        print(k,name,dim,flush=True)
        head+='"chart '+name+'";J=std(ideal('+','.join(form(g) for g in gens)+'));\n'
        for x in piv:
            head+='for(h=0;h<10;h++){ideal N=std(quotient(J,ideal('+str(x)+')));if(size(reduce(N,J))==0){kill N;break;} J=N;kill N;}if(h==10){"ERROR";}\n'
        head+='if(dim(J)!='+str(dim-10)+' || size(reduce(I,J))!=0){"ERROR";}L['+str(k)+']=J;\n'
    head+='''for(i=1;i<=size(L);i++){
       J=L[i]; "INDEX"; i; dim(J); J;
       for(j=1;j<=size(L);j++){if(i!=j && size(reduce(L[j],J))==0){"inside";j;}}
       "ZERO"; for(j=1;j<=nvars(R);j++){if(reduce(var(j),J)==0){string(var(j));}}
       if(reduce(a15*a24-2*a16*a23+a17*a22+a21*a25-a24*a25,J)==0){"Fzero";}
    }
    "done";quit;
    '''
    Path('closure.sing').write_text(head)
if __name__=='__main__':script()
