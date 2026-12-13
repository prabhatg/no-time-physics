"""Generate small integer supersolutions and subsolutions for Lean and a separate Z3 check."""
from latency import *
def emit():
    coeff=[comb(256,128+j) for j in range(46)]
    q=4**128
    lean=['import Std','namespace Exact','set_option maxRecDepth 10000','set_option maxHeartbeats 5000000',
        'def factorial : Nat → Nat | 0 => 1 | n+1 => (n+1)*factorial n',
        'def g : List Nat := ['+','.join(map(str,coeff))+']',
        '''def certified : Bool := (List.range 46).all fun i =>
  decide (g[i]! * factorial (128+i) * factorial (128-i) = factorial 256)
def valid (v : List Nat) (over : Bool) : Bool := (List.range v.length).all fun i =>
  let z := ((List.range v.length).map fun j => g[(i-j)+(j-i)]! * v[j]!).sum
  let r := 9*(4^128)*v[i]!
  (v[i]! > 0) && (if over then decide (10*z > r) else decide (10*z < r))
theorem coefficients : certified = true := by decide +kernel
#print axioms coefficients''']
    smt=['(set-logic QF_LIA)','(set-option :timeout 20000)']
    out,w0=table('vectors','width i value rowScaled unitScaled signedGap')
    for n in [33,45,46]:
        _,vec,_,_=certify(n)
        v=np.array([int(10**9*x//max(vec)) for x in vec],object)
        z=gram(n)@v
        assert (v>0).all()
        for i in range(n):
            assert (10*z[i]-9*q*v[i])*(1 if n==46 else -1)>0
            w0([n,i,v[i],10*z[i],9*q*v[i],10*z[i]-9*q*v[i]])
        lean+=['def v%d : List Nat := ['%n+','.join(map(str,v))+']',
            'theorem rows%d : v%d.length = %d ∧ valid v%d %s = true := by decide +kernel'%(n,n,n,n,'true' if n==46 else 'false'),
            '#print axioms rows%d'%n]
        # Independent integer convolution from binomial coefficients, no rounded decimal bounds.
        smt+=['(echo "support %d")'%n,'(push)']
        for i in range(n):
            smt+=['(define-fun x%d () Int %d)'%(i,v[i])]
        for i in range(n):
            terms=' '.join('(* %d x%d)'%(sum(comb(128,k)*comb(128,k+abs(i-j)) for k in range(129-abs(i-j))),j) for j in range(n))
            smt+=['(define-fun bad%d () Bool (%s (* 10 (+ %s)) (* %d x%d)))'%(i,'<=' if n==46 else '>=',terms,9*q,i)]
        smt+=['(assert (or '+' '.join('bad%d'%i for i in range(n))+'))','(check-sat)','(pop)']
    out.close()
    open('Exact.lean','w').write('\n'.join(lean+['end Exact'])+'\n')
    open('rows.smt2','w').write('\n'.join(smt)+'\n')
if __name__=='__main__':emit()
