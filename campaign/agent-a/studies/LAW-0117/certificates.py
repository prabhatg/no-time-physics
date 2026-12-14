from readers import rows
import itertools
def certificate():
    data=rows('counts')
    groups=[]
    print('import Std\nnamespace Counts')
    print('abbrev Reading := Int × Int')
    for j,first in enumerate(['+1','-1']):
        for label,tag in [(1,'P'),(-1,'N')]:
            pts=[(int(a['right']),int(a['left'])) for a in data if int(a['sign'])==label and a['first']==first]
            assert len(pts)==10
            print(f'def {tag}{j} : List Reading := {pts}')
    print('''
def safe (p q : Reading) : Bool :=
  decide (p.1 - q.1 ≥ 153 ∨ q.1 - p.1 ≥ 153 ∨ p.2 - q.2 ≥ 153 ∨ q.2 - p.2 ≥ 153)
def apart (ps ns : List Reading) := ps.all (fun p => ns.all (safe p))
set_option maxRecDepth 8192
set_option maxHeartbeats 8000000
theorem allLeftFirst : apart P1 N1 = true := by decide
theorem allRightFirst : apart P0 N0 = true := by decide
theorem sharp : (20541,21258) ∈ P0 ∧ (20541,21411) ∈ N0 := by decide
def code (x : Int) : Nat :=
  (if x>20541 then 1 else 0) + (if x>20719 then 1 else 0) +
  (if x>21077 then 1 else 0) + (if x>21258 then 1 else 0)
def separate (p q : Reading) := code p.1 != code q.1 || code p.2 != code q.2
def valid (ps ns : List Reading) := ps.all (fun p => ns.all (separate p))
theorem fourRight : valid P0 N0 = true := by decide
theorem fourLeft : valid P1 N1 = true := by decide
#print axioms allLeftFirst
#print axioms allRightFirst
#print axioms sharp
#print axioms fourRight
#print axioms fourLeft
end Counts''')
if __name__=='__main__':certificate()
