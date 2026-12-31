import Mathlib
namespace L502
open Finset
variable {A B C : Type} (f g : A ≃ B)
def step := f.trans g.symm
theorem relative (i : A) : step f g i = g.symm (f i) := rfl
theorem opposite (i : A) : step g f (step f g i) = i := by simp [step]
theorem cancelMiddle (u : B ≃ C) (i : A) :
    step (f.trans u) (g.trans u) i = step f g i := by simp [step]
theorem relabel (u : A ≃ A) (v : B ≃ B) (i : A) :
    step ((u.symm.trans f).trans v) ((u.symm.trans g).trans v) (u i) = u (step f g i) := by simp [step]
theorem sameCell (i : A) : step f f i = i := by simp [step]
theorem insert (u : A ≃ C) (v : C ≃ B) (h : u.trans v = f) :
    step (u.trans v) g = step f g := by rw [h]
theorem iter (j : ℤ) (k : ℕ) : (fun x : ℤ => x+1)^[k] j = j + k := by
  induction k with
  | zero => simp
  | succ k ih => rw [Function.iterate_succ_apply',ih]; push_cast; ring
variable (a b c d e h j k l m n p q r s t u v w x y z : ℝ)
theorem pushPull : (j+1-j)+(j-1-j)=0 := by ring
theorem seam : (0-(n-1))=1-n := by ring
theorem subdivision : (b-a)+(c-b)+(d-c)=d-a := by ring
theorem memoryAlias : q*(x+a*j)=q*x+q*a*j := by ring
theorem orientation : q*(x-a)-q*x= -(q*a) := by ring
theorem phaseArea : q*(x+a)-q*x=q*a := by ring
theorem twoPaths : q*(x+a)-q*(x+b)=q*(a-b) := by ring
theorem phaseScale (hb : b≠0) : (q/b)*(b*a)=q*a := by field_simp <;> ring
theorem matterMoved (hs : m+n≠0) :
    n*a/(m+n)-(-m*a/(m+n))=a := by field_simp <;> ring
theorem center (hs : m+n≠0) :
    m*(n*a/(m+n))+n*(-m*a/(m+n))=0 := by field_simp <;> ring
theorem momentum : (x+q)+(y-q) = x+y := by ring
theorem cost : n*((x+q)^2-x^2)+m*((y-q)^2-y^2)=
    2*q*(n*x-m*y)+(m+n)*q^2 := by ring
theorem lockedLength (h1 : q*a=h) (h2 : q^2=2*m*d) :
    2*m*d*a^2=h^2 := by rw [← h2,← h1]; ring
theorem gapRigidity (hm : m>0) (ha : a>0)
    (h1 : 2*m*d*a^2=h^2) (h2 : 2*m*e*a^2=h^2) : d=e := by
  apply mul_left_cancel₀ (show 2*m*a^2≠0 by positivity)
  linear_combination h1-h2
theorem recoilRatio (hm : m>0) (ha : a>0)
    (h1 : 2*m*d*a^2=h^2) (h2 : 8*m*r*a^2=h^2) : d=4*r := by
  apply mul_left_cancel₀ (show 2*m*a^2≠0 by positivity)
  linear_combination h1-h2
theorem dimer (hn : x^2+y^2=1) :
    (1-2*x^2)^2+(-2*x*y)^2=1 := by linear_combination 4*x^2*hn
theorem arbitraryGap : (c+d)-(c-d)=2*d := by ring
theorem pulse (ha : a+b=1) : a*(j+1)+b*j=j+a := by
  linear_combination j*ha
theorem compensated : (a+b)-(c+d) = (a-c)+(b-d) := by ring
theorem positiveRate (h1 : 0<p) (h2 : p<1) : (1-p)^2<1 := by nlinarith
theorem reversal : (a-(-a))/2=a := by ring
theorem twinLoss : (1-p)*(1-p)+p*(1-p)+p=1 := by ring
theorem quadrature : ((a+b)^2+(c+d)^2-(a^2+c^2)-(b^2+d^2))/2=a*b+c*d := by ring
theorem commutator : (u-x)*p*z = u*p*z-x*p*z := by ring
theorem channel (hg : l>0) :
    2*(l*a*p)*(l*a*p)/l^3 = a^2*(2*p^2/l) := by field_simp <;> ring
theorem offDiagonal (hg : l>0) :
    2*(l*a*p)*x/l^3=a*(2*p*x/l^2) := by field_simp <;> ring
theorem averageMass (h1 : a=b-c) (h2 : c=0) : a=b := by linarith
theorem squarePitch (h1 : x=m*r^2) (h2 : a=b*r) :
    b^2*x=m*a^2 := by rw [h1,h2]; ring
theorem movement (hm : m>0) (hr : r>0) (h1 : x=m*r^2) (h2 : y=m*r*v) :
    y/x=v/r := by rw [h1,h2]; field_simp <;> ring
theorem projection (ha : a>0) (h1 : b^2≤a*c) :
    (b/a)^2 ≤ c/a := by
  rw [div_pow]
  apply (div_le_div_iff₀ (by positivity) ha).2
  nlinarith [mul_le_mul_of_nonneg_right h1 ha.le]
theorem gramSlack : (a^2+b^2)*(c^2+d^2)-(a*c+b*d)^2=(a*d-b*c)^2 := by ring
theorem crossBound (ha : 0≤a) (hb : 0≤b) (hc : 0≤c)
    (h1 : (x-y)^2 ≤ a*b) (h2 : a≤c) : (x-y)^2≤c*b :=
  h1.trans (mul_le_mul_of_nonneg_right h2 hb)
theorem biasedTag : (x+2*t*y+t^2*z)-x=t*(2*y+t*z) := by ring
theorem unitFix (ht : t≠0) (hx : x≠0) : (t*y)/(t*x)=y/x := by field_simp <;> ring
theorem perturb (hu : 0<u) (hv : 0<v) :
    y/u-x/v=(v*(y-x)+x*(v-u))/(u*v) := by field_simp <;> ring
theorem pumpIdentity {ι : Type} (S : Finset ι) (v t : ι → ℝ)
    (hv : ∀ i ∈ S, t i = m*r*v i) :
    (∑ i ∈ S, t i) = m*r*(∑ i ∈ S, v i) := by
  rw [Finset.mul_sum]
  exact Finset.sum_congr rfl hv
theorem finiteSum {ι : Type} (S : Finset ι) (v t : ι → ℝ)
    (ht : ∀ i ∈ S, t i = m-v i) (hv : (∑ i ∈ S, v i)=0) :
    (∑ i ∈ S, t i) = S.card*m := by
  calc
    _ = ∑ i ∈ S, (m-v i) := Finset.sum_congr rfl ht
    _ = _ := by rw [Finset.sum_sub_distrib,hv]; simp
theorem twoCharges : (q*a-q*b)+(q*b-q*c)+(q*c-q*a)=0 := by ring
theorem noPhase (ha : a=0) : q*a=0 := by simp [ha]
theorem priorHalf : ((4:ℝ)/3)^2 ≠ 2 := by norm_num
theorem populationGap : (1:ℝ)/3≠1/2 := by norm_num
theorem tagCancel : (x+2*a*y+a^2*z) - 2*a*(y+a*z) + a^2*z=x := by ring
theorem uniqueAxis (h : a*d-b*c ≠ 0)
    (h1 : a*x+b*y=0) (h2 : c*x+d*y=0) : x=0 ∧ y=0 := by
  have hx : (a*d-b*c)*x=0 := by linear_combination d*h1 - b*h2
  have hy : (a*d-b*c)*y=0 := by linear_combination a*h2 - c*h1
  exact ⟨(mul_eq_zero.mp hx).resolve_left h, (mul_eq_zero.mp hy).resolve_left h⟩
end L502

#print axioms L502.relative
#print axioms L502.opposite
#print axioms L502.cancelMiddle
#print axioms L502.relabel
#print axioms L502.sameCell
#print axioms L502.insert
#print axioms L502.iter
#print axioms L502.pushPull
#print axioms L502.seam
#print axioms L502.subdivision
#print axioms L502.memoryAlias
#print axioms L502.orientation
#print axioms L502.phaseArea
#print axioms L502.twoPaths
#print axioms L502.phaseScale
#print axioms L502.matterMoved
#print axioms L502.center
#print axioms L502.momentum
#print axioms L502.cost
#print axioms L502.lockedLength
#print axioms L502.gapRigidity
#print axioms L502.recoilRatio
#print axioms L502.dimer
#print axioms L502.arbitraryGap
#print axioms L502.pulse
#print axioms L502.compensated
#print axioms L502.positiveRate
#print axioms L502.reversal
#print axioms L502.twinLoss
#print axioms L502.quadrature
#print axioms L502.commutator
#print axioms L502.channel
#print axioms L502.offDiagonal
#print axioms L502.averageMass
#print axioms L502.squarePitch
#print axioms L502.movement
#print axioms L502.projection
#print axioms L502.gramSlack
#print axioms L502.crossBound
#print axioms L502.biasedTag
#print axioms L502.unitFix
#print axioms L502.perturb
#print axioms L502.pumpIdentity
#print axioms L502.finiteSum
#print axioms L502.twoCharges
#print axioms L502.noPhase
#print axioms L502.priorHalf
#print axioms L502.populationGap
#print axioms L502.tagCancel
#print axioms L502.uniqueAxis
