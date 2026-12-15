import Std
namespace Face
set_option maxHeartbeats 4000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

-- Four corner cycle determinant, c twice the cosine
theorem loopDet (d c : Int) :
  (d*d-2)*(d*d-2)-2-c = (d*d*d*d-4*d*d+2)-c := by poly
theorem logSlope (r : Int) :
  1+r*r-2*r = (1-r)*(1-r) := by poly
theorem modeRecurrence (r b : Int) :
  (1+r*r)*(r*b)-r*b-r*(r*(r*b))=0 := by poly
theorem modeZero (r : Int) : 1+r*r-2*r*r=1-r*r := by poly
theorem toeplitz (a b r : Int) :
  a*a+2*r*a*b+b*b = (a+r*b)*(a+r*b)+(1-r*r)*b*b := by poly
theorem rankOne (p q r s x : Int) (h : p*s=q*r) :
  (p*x)*(s*x)-(q*x)*(r*x)=0 := by
  rw [show (p*x)*(s*x) = (p*s)*(x*x) by poly, h]
  poly
theorem noAlias (M a b i j : Int) (_h : 0 ≤ M)
    (A : -M ≤ a ∧ a ≤ M) (B : -M ≤ b ∧ b ≤ M)
    (I : -(2*M+4) ≤ i ∧ i ≤ 2*M+4) (J : -4 ≤ j ∧ j ≤ 4) :
    -(4*M+12)< a-b+i+j ∧ a-b+i+j <4*M+12 := by omega
theorem noCut (m i j : Int) (a : -m ≤ i ∧ i ≤ m)
    (b : -m ≤ j ∧ j ≤ m) (h : i-j > 0) : 0 < i-j ∧ i-j ≤ 2*m := by omega
theorem gauss (a b c d n : Int) (h : a+b+c+d=0) :
    (n+a)-n=a ∧ (n+a+b)-(n+a)=b ∧ (n+a+b+c)-(n+a+b)=c ∧ n-(n+a+b+c)=d := by omega
theorem tail (n a b c : Int) (x : -3 ≤ a ∧ a ≤ 3)
    (y : -4 ≤ b ∧ b ≤ 4) (z : -2 ≤ c ∧ c ≤ 2) (h : n≥19 ∨ n≤ -19) :
    ((n+a).natAbs+(n+b).natAbs+(n+c).natAbs+n.natAbs) ≥ 66 := by omega
theorem schur (x y c b : Int) :
  (x-c*y)*(x-c*y)+b*b*y*y=x*x-2*c*x*y+(c*c+b*b)*y*y := by poly
theorem stretch (x y : Int) :
   2*(x*x+y*y)-(x-y)*(x-y)=(x+y)*(x+y) := by poly
theorem spectralMoment (w u x : Int) :
    w*(x-u)*(x-u) = w*x*x - 2*u*w*x + w*u*u := by poly
theorem binomial (x a b : Int) :
   (x-a)*(x-b)=x*x-(a+b)*x+a*b := by poly
theorem varianceSum (x y a b : Int) :
   (a+b)*(a*x*x+b*y*y)-(a*x+b*y)*(a*x+b*y)=a*b*(x-y)*(x-y) := by poly
theorem helix (x y : Int) :
   (x*y-1) = x*(y-x)+(x*x-1) := by poly
theorem ward (x y z : Int) :
   (y*y+z*z)*x - x*y*y - x*z*z = 0 := by poly
theorem rest (x s : Int) :
   2*(1+x)+(x*x+s) = (1+x)*(1+x)+1+s := by poly
theorem denominator (x y b : Int) :
   (x+b+y)*(x+b-y) = (x+b)*(x+b) - y*y := by poly
theorem current (a b c : Int) : (a-b)+(b-c)+(c-a)=0 := by omega

-- If bounded-degree iterates leave any finite list, invariant span is impossible.
theorem escaped {α : Type} (S : α → Prop) (f : α → α) (x : α)
    (start : S x) (leaves : ∃ n : Nat, ¬ S (Nat.repeat f n x)) :
    ∃ y, S y ∧ ¬ S (f y) := by
  by_cases h : ∃ y, S y ∧ ¬ S (f y)
  · exact h
  · have step : ∀ y, S y → S (f y) := by
      intro y hy
      by_cases hf : S (f y)
      · exact hf
      · exact False.elim (h ⟨y,hy,hf⟩)
    have all : ∀ n : Nat, S (Nat.repeat f n x) := by
      intro n
      induction n with
      | zero => exact start
      | succ n ih => exact step _ ih
    obtain ⟨k, hk⟩ := leaves
    exact False.elim (hk (all k))
#print axioms loopDet
#print axioms logSlope
#print axioms modeRecurrence
#print axioms modeZero
#print axioms toeplitz
#print axioms rankOne
#print axioms noAlias
#print axioms noCut
#print axioms gauss
#print axioms tail
#print axioms schur
#print axioms stretch
#print axioms spectralMoment
#print axioms binomial
#print axioms varianceSum
#print axioms helix
#print axioms ward
#print axioms rest
#print axioms denominator
#print axioms current
#print axioms escaped
end Face
