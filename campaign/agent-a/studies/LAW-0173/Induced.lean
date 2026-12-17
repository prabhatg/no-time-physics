import Std
namespace Induced
set_option maxHeartbeats 4000000
macro "norm173" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals omega))
-- Discrete moment rearrangement, arbitrary finite quadrature with cleared weights.
def sharp (a x b : Int) := if x ≤ a then b else 0
theorem rearrange (a x b f : Int) (h : 0 ≤ f) (g : f ≤ b) :
 0 ≤ (x-a)*(f-sharp a x b) := by
 unfold sharp
 split
 · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
 · exact Int.mul_nonneg (by omega) (by omega)
def acc (xs : List Int) (f : Int → Int) := (xs.map f).sum
theorem bathtub (a : Int) (b f : Int → Int)
 (lo : ∀ x, 0 ≤ f x) (hi : ∀ x, f x ≤ b x) (xs : List Int) :
 a * acc xs (fun x => f x - sharp a x (b x)) ≤
 acc xs (fun x => x*(f x - sharp a x (b x))) := by
 induction xs with
 | nil => simp [acc]
 | cons x xs ih =>
   have h := rearrange a x (b x) (f x) (lo x) (hi x)
   rw [Int.sub_mul] at h
   unfold acc at *
   simp only [List.map_cons,List.sum_cons,Int.mul_add]
   omega
theorem countBudget (a j k : Int) (p : 0<a) (h : a*j≤k)
 (g : k=a*a) : j≤a := by
 apply Classical.byContradiction; intro h1
 have := Int.mul_pos p (show 0<j-a by omega)
 rw [Int.mul_sub] at this
 omega
theorem secondMoment (a b : Int) : (a-b)*(a-b) = a*a-a*b-b*a+b*b := by norm173
theorem contact (x w : Int) : (1-6*x)*w=w-6*x*w := by norm173
theorem ghost (v : Int) : (4*v-6*v)-2*v = -4*v := by omega
theorem chiral (n v : Int) : 2*n+(n+v)-4*v=3*(n-v) := by omega
theorem higgsPair (n v k : Int) : 3*((n-k)-(v-k))=3*(n-v) := by omega
theorem hidden : 3*(112-133:Int)=3*(7-28:Int) := by decide
theorem signedColor (b : Int) : 2*b-(-4*b)=6*b := by omega
theorem conical (n a b : Int) : (n*b+(n-1)*a)-n*b=(n-1)*a := by omega
theorem gaugeDefect (n k : Int) : -k-k-n*(-k-k)=(n-1)*(k+k) := by norm173
theorem hodge (x y z b : Int) (h : x-y+z=b) : y-x-z= -b := by omega
theorem equalLift (a b : Int) : a*(b+b)=a*b+a*b := by norm173
theorem finiteHeat (x : Int) : x-x*x-x*x+x*x*x=x*(1-x)*(1-x) := by norm173
theorem finiteCancel (a b d : Int) (h : a+b+d=0)
 (j : a+2*b+3*d=0) : a=d ∧ b= -2*d := by omega
theorem traceMoment (x y : Int) :
 (x*x*x+y*y*y)+(x*x*x+y*y*y)=(x*x+y*y+x*x+y*y+x*x+y*y)*(x+y)-(x+y)*(x+y)*(x+y) := by norm173
theorem linkedSpecies (s a t n : Int) (h : s*a<t) (p : 0<n) :
 n*s*a<n*t := by
 have g:=Int.mul_pos p (show 0<t-s*a by omega)
 rw [Int.mul_sub,←Int.mul_assoc] at g
 omega
theorem ito (p d : Int) : p*p+p*p-d=2*(p*p)-d := by omega
theorem layerUnique (a b d : Int) (p : 16+8*a+6*b+5*d=0)
 (q : 1+a+b+d=0) (r : 16+24*a+30*b+35*d=0) :
 a= -9 ∧ b=16 ∧ d= -8 := by omega
theorem layerWeight (a b c d : Int) :
 -(a - 9*b + 16*c - 8*d)= -a+9*b-16*c+8*d := by omega
theorem boostedTime (t r : Int) :
 15*t+t+2*r=2*(9*t-(t-r)) := by omega
theorem logTransport (a : Int) : 40*a-3*(18*a-8*a)=10*a := by omega
theorem flatRatio (a : Int) : 40*a-(18*a-8*a)=30*a := by omega
theorem weyl (n : Int) : (n+1)*(n+2)-n*(n-1)=4*n+2 := by norm173
theorem halfShift (n h : Int) (p : (n+1)*(n+2)-n*(n-1)=4*n+2*h) : h=1 := by
 have := weyl n
 omega
theorem passive (k d : Int) (h : 2*k=d) (p : 0<d) : d≥2 := by omega
theorem primitive (k d : Int) (h : 2*k=d) (p : 0<d)
 (m : ∀ j : Int, 0<j → d≤2*j) : d=2 := by
 have := m 1 (by decide)
 omega
theorem kinetic (x y : Int) : y*y-x*y-x*y+x*x=(y-x)*(y-x) := by norm173
theorem split (a b c : Int) : a*(b-c)+a*c=a*b := by norm173
theorem fixedVolume (n w u c : Int) :
 c*(n-w)-c*(n-u)= -c*w+c*u := by norm173
theorem passiveSum (xs : List Int) (k : Int) :
 (xs.map (fun w => k*w)).sum=k*xs.sum := by
 induction xs with
 | nil => simp
 | cons x xs ih => simp only [List.map_cons,List.sum_cons,ih,Int.mul_add]
theorem phaseTest (a b d : Int) (h : a-b=9) :
 d*a-d*b=d*9 := by rw [←Int.mul_sub,h]
-- Probability transfer over a finite order, nonnegative scaled transition weights.
-- The net positional drift vanishes for any bistochastic channel.
theorem triangularRow (i j p : Int) (le : i≤j) (n : 0≤p)
 (s : (j-i)*p≤0) : j=i ∨ p=0 := by
 by_cases e : j=i
 · exact Or.inl e
 · right
   apply Classical.byContradiction; intro h
   have := Int.mul_pos (show 0<j-i by omega) (show 0<p by omega)
   omega
theorem zeroSum (xs : List Int) (h : ∀ x ∈ xs, 0≤x) (g : xs.sum=0) :
 ∀ x ∈ xs, x=0 := by
 have nn : ∀ ys : List Int, (∀ y ∈ ys, 0≤y) → 0≤ys.sum := by
   intro ys
   induction ys with
   | nil => simp
   | cons x ys ih =>
     intro f
     rw [List.sum_cons]
     exact Int.add_nonneg (f x (by simp)) (ih (by intro y k; exact f y (by simp [k])))
 induction xs with
 | nil => simp
 | cons x xs ih =>
   have t : ∀ y ∈ xs, 0≤y := by intro y k; exact h y (by simp [k])
   have := nn xs t
   have hx := h x (by simp)
   rw [List.sum_cons] at g
   intro y k
   rcases List.mem_cons.mp k with e|e
   · omega
   · exact ih t (by omega) y e
def transport (x : Int × Int × Int) := (x.2.1 - x.1) * x.2.2
theorem bistochasticDrift (l : List (Int × Int × Int)) :
 (l.map transport).sum =
 (l.map (fun x => x.2.1*x.2.2)).sum - (l.map (fun x => x.1*x.2.2)).sum := by
 induction l with
 | nil => simp
 | cons x l ih =>
   simp only [List.map_cons,List.sum_cons,ih]
   unfold transport
   rw [Int.sub_mul]
   omega
theorem noForward (l : List (Int × Int × Int))
 (bal : (l.map (fun x => x.2.1*x.2.2)).sum = (l.map (fun x => x.1*x.2.2)).sum)
 (ord : ∀ x ∈ l, x.1 ≤ x.2.1 ∧ 0 ≤ x.2.2) :
 ∀ x ∈ l, x.2.1=x.1 ∨ x.2.2=0 := by
 have nn : ∀ v ∈ l.map transport, 0 ≤ v := by
   intro v hv
   obtain ⟨x,hx,rfl⟩ := List.mem_map.mp hv
   have e := ord x hx
   unfold transport
   exact Int.mul_nonneg (by omega) e.2
 have z := zeroSum _ nn (by rw [bistochasticDrift,bal];omega)
 intro x hx
 have h := z (transport x) (List.mem_map.mpr ⟨x,hx,rfl⟩)
 unfold transport at h
 exact triangularRow _ _ _ (ord x hx).1 (ord x hx).2 (by omega)
theorem wireUncertainty (m n s c t : Int) (h : c*c+s*s=t*t) :
 m*n-c*c-s*s=m*n-t*t := by omega
theorem triangleCancel (a b l : Int) (h : l*a=b) :
 b*a-l*a*a=0 := by rw [h];omega
theorem chainResponse (u w r : Int) :
 (u+w*r)*(u-w*r)=u*u-w*w*r*r := by norm173
theorem areaScale (w n t : Int) (h : 0<n) (g : w*n=t*n) : w=t :=
 Int.eq_of_mul_eq_mul_right (Int.ne_of_gt h) g
theorem squareNoise (k d : Int) (h : d≤2*k) : 4*k*k-2*k≤4*k*k-d := by omega
theorem twoModes (p q r s : Int) : (p-q)*(r-s)=p*r-q*r-p*s+q*s := by norm173
#print axioms rearrange
#print axioms bathtub
#print axioms countBudget
#print axioms secondMoment
#print axioms contact
#print axioms ghost
#print axioms chiral
#print axioms higgsPair
#print axioms hidden
#print axioms signedColor
#print axioms conical
#print axioms gaugeDefect
#print axioms hodge
#print axioms equalLift
#print axioms finiteHeat
#print axioms finiteCancel
#print axioms traceMoment
#print axioms linkedSpecies
#print axioms ito
#print axioms layerUnique
#print axioms layerWeight
#print axioms boostedTime
#print axioms logTransport
#print axioms flatRatio
#print axioms weyl
#print axioms halfShift
#print axioms passive
#print axioms primitive
#print axioms kinetic
#print axioms split
#print axioms fixedVolume
#print axioms passiveSum
#print axioms phaseTest
#print axioms triangularRow
#print axioms zeroSum
#print axioms bistochasticDrift
#print axioms noForward
#print axioms wireUncertainty
#print axioms triangleCancel
#print axioms chainResponse
#print axioms areaScale
#print axioms squareNoise
#print axioms twoModes
end Induced
