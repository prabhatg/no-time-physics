import Std
namespace Transport
set_option maxHeartbeats 4000000
macro "norm172" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals omega))
-- Integer polynomial statements or rational reductions after clearing denominators.
theorem pairVertex (p q : Int) : (p+q)+(p-q)=p+p := by omega
theorem endVertex (r u : Int) : (r+u)*(r+u)-u*u=r*(r+u+u) := by norm172
theorem heatKinetic (r e m : Int) : m-r+(r+e-m)=e := by omega
theorem segmentWard (a b p : Int) : (a-b)*p=a*p-b*p := by norm172
theorem totalWard (a b p q : Int) :
 -(a*(p+q))+(a-b)*p+b*p+a*q=0 := by norm172
theorem stopDeficit (d r : Int) : (r+d)-d=r := by omega
theorem softWeight (u : Int) : (1+u)*(1-u)=1-u*u := by norm172
theorem oppositeRays (u : Int) : 1+u+(1-u)=2 := by omega
theorem powerDecomposition (a b c d : Int) :
 (a+c)*(a+c)+(b+d)*(b+d) =
 a*a+b*b+c*c+d*d+(a*c+b*d)+(a*c+b*d) := by norm172
theorem pairVariance (m v : Int) : (v+m*m)+(v+m*m)+m*m+m*m =
 v+v+(m+m)*(m+m) := by norm172
theorem coherentLimit (a b : Int) (h : a+b=1) : 1-a-b=0 := by omega
theorem parallelZero (r j p : Int) (h : r=j) (g : j=p) : r-j-j+p=0 := by omega
theorem quadrupole (u : Int) : (1-u*u)*(1-u*u)=1-u*u-u*u+u*u*u*u := by norm172
theorem fdtSandwich (a b c d : Int) : a*(b+c)*d=a*b*d+a*c*d := by norm172
theorem dissipative (x y a b : Int) :
 x*(a*x-b*y)+y*(b*x+a*y)=a*(x*x+y*y) := by norm172
theorem gaussianWork (j x y : Int) : j*(x+y)*j=j*x*j+j*y*j := by norm172
theorem drivenClock (w n : Nat → Int) (h : ∀ i, n i = w i + w i) (k : Nat) :
 (List.range k).foldl (fun a i => a + (n i - w i - w i)) (0:Int) = 0 := by
 have t : ∀ l : List Nat, l.foldl (fun a i => a + (n i - w i - w i)) (0:Int) = 0 := by
  intro l
  induction l with
  | nil => rfl
  | cons a l ih =>
    rw [List.foldl_cons, show (0:Int) + (n a - w a - w a) = 0 by rw [h];omega]
    exact ih
 exact t _
theorem gapBound (q p s : Int) (h : 5*p ≤ 28*q) (b : s ≤ p) :
 5*s ≤ 28*q := by omega
theorem budget (r b : Int) (p : r>0) (h : 1000000000*b≤r) : b<r := by omega
theorem markBalance (p q : Int) : (p+q)*(p+q)-(p-q)*(p-q)=p*q+p*q+p*q+p*q := by norm172
theorem clockDeficit (m n f : Int) : n*(m-m*m)+f*m*m=n*m+(f-n)*m*m := by norm172
theorem renewalSecond (d v k b s : Int) (h : v=s+d*b*b) (g : s=k-d*b*b) : v=k := by omega
theorem renewalThird (a b v k t r : Int)
 (h : r=k+a*b*v-t*b*b*b) : t*b*b*b=k+a*b*v-r := by omega
theorem thirdUnique (a b u v : Int) (p : 0<b)
 (h : a-u*b*b*b=a-v*b*b*b) : u=v := by
 have hb:=Int.mul_pos (Int.mul_pos p p) p
 apply Int.eq_of_mul_eq_mul_right (Int.ne_of_gt hb)
 simp only [←Int.mul_assoc];omega
theorem waitCovariance (u v : Int) (h : 3*v ≥ u) : 6*v ≥ u+u := by omega
theorem memoryGap (x y t : Int) : x*t-y*t=(x-y)*t := by norm172
theorem nullsCount (up down silent : Int) : up+down+silent-(up-down)=down+down+silent := by omega
theorem residualCost (s t w : Int) : (s-w)+(w-t)=s-t := by omega
theorem timeScale (k a d : Int) : k*(a*d)=(k*a)*d := by norm172
theorem commonTransfer (x y r : Int) : (x*r)*y=(y*r)*x := by norm172
theorem twoStepCurrent (w x y z : Int) :
 (w+x)*(y+z)-(w*y+x*z)=w*z+x*y := by norm172
-- Finite real matrix version. K_ij is the causal impulse response.
def form (K : Nat → Nat → Int) (j : Nat → Int) (xs ys : List Nat) : Int :=
 (xs.map (fun i => (ys.map (fun l => j i * K i l * j l)).sum)).sum
theorem sumPair (f g : Nat → Int) (xs : List Nat) :
 (xs.map (fun i => f i+g i)).sum = (xs.map f).sum+(xs.map g).sum := by
 induction xs with
 | nil => simp
 | cons i xs ih => simp only [List.map_cons,List.sum_cons,ih];omega
theorem splitForm (A B : Nat → Nat → Int) (j : Nat → Int) (xs ys : List Nat) :
 form (fun i l => A i l + B i l) j xs ys=form A j xs ys + form B j xs ys := by
 simp only [form,Int.mul_add,Int.add_mul,sumPair]
theorem transposeForm (K : Nat → Nat → Int) (j : Nat → Int) (xs ys : List Nat) :
 form (fun i l => K l i) j xs ys = form K j ys xs := by
 induction xs with
 | nil =>
  simp [form]
  induction ys with
  | nil => rfl
  | cons l ys h => simp [←h]
 | cons i xs ih =>
  have col : form K j ys (i::xs) =
    (ys.map (fun l => j i*K l i*j l)).sum+form K j ys xs := by
    simp only [form,List.map_cons,List.sum_cons,sumPair]
    simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
  rw [col,←ih]
  simp only [form,List.map_cons,List.sum_cons]
theorem workVariance (K V : Nat → Nat → Int) (j : Nat → Int) (xs : List Nat)
 (fdt : ∀ i l, V i l = K i l + K l i) :
 form V j xs xs = form K j xs xs + form K j xs xs := by
 have eq : V = fun i l => K i l + (fun a b => K b a) i l := by
  funext i l;exact fdt i l
 rw [eq,splitForm,transposeForm]
-- Path weights after clearing a common denominator. q is the time-reversed weight.
theorem integralFT (p q e : Nat → Int) (L : List Nat) (D : Int)
 (h : ∀ i, p i * e i = D * q i) (hn : (L.map q).sum=(L.map p).sum) :
 (L.map (fun i => p i * e i)).sum = D*(L.map p).sum := by
 rw [←hn]
 clear hn
 induction L with
 | nil => simp
 | cons i L ih => simp only [List.map_cons,List.sum_cons,Int.mul_add];rw [ih,h]
theorem bathDefect (p q : Int) :
 (p*p+q*q)+(p*p+q*q)-(p+q)*(p+q)=(p-q)*(p-q) := by norm172
theorem gaussCondition (v b : Int) : v-b-b=0 ↔ v=b+b := by omega
theorem poissonIFT (x y r : Int) (h : x=r*y) :
 x*(1-r)+r*y*(r-1)=0 := by rw [h];norm172
theorem firstLaw (z s t : Int) (h : z=s*t) : z-s*t=0 := by omega
theorem clausius (a b c : Int) (h : a*b=c) (j : Int) : j*a*b=j*c := by rw [Int.mul_assoc,h]
theorem tiltIdentity (k r n : Int) (h : k*r= -8*n) : k*r+8*n=0 := by omega
theorem convergence (q u v : Int) (p : q>0) (h : q*u ≤ q*v) : u ≤ v := by
 exact Int.le_of_mul_le_mul_left h p
theorem sumLower (l : List Int) (a : Int) (h : ∀ v ∈ l, a≤v) :
 a*(l.length:Int)≤l.sum := by
 induction l with
 | nil => simp
 | cons x l ih =>
   have hx:=h x (by simp)
   have t:=ih (by intro v hv;exact h v (by simp [hv]))
   simp only [List.length_cons,List.sum_cons,Int.natCast_add,Int.natCast_one,Int.mul_add,Int.mul_one]
   omega
theorem insertRoute (a b : Int) (j : Nat) (g : Nat → Int)
 (h : ∀ i, g (i+1)=a*b*g i) :
 g (j+1)+g (j+1)+g (j+1)+g j=(1+a*b+a*b+a*b)*g j := by rw [h];norm172
theorem diracFactor (p m : Int) : (p-m)*(p+m)=p*p-m*m := by norm172
theorem phaseObstruction (a k : Int) (h : k≠0) : a+k ≠ a-k := by omega
theorem signedPulse (x y z g : Int) : g*(x-y-y+z)=g*x-g*y-g*y+g*z := by norm172
-- Gram/covariance bound once the positive square root is chosen.
theorem sqNonneg (x : Int) : 0 ≤ x*x := by
 by_cases h : 0≤x
 · exact Int.mul_nonneg h h
 · have h0 : 0≤ -x := by omega
   simpa only [Int.neg_mul_neg] using Int.mul_nonneg h0 h0
theorem diagonalRow (xs : List Int) :
 0 ≤ (xs.map (fun x => x*x)).sum := by
 induction xs with
 | nil => simp
 | cons x xs ih =>
  simp only [List.map_cons,List.sum_cons]
  exact Int.add_nonneg (sqNonneg x) ih
theorem detPair (a b c : Int) : a*b-c*c ≤ a*b := by
 have h:=sqNonneg c
 omega
theorem rankBudget (m r n : Int) (h : n≤m+m) (j : r+r≤n) : r≤m := by omega
theorem hadamardStep (a b p q : Int) (h : 0≤a) (j : a≤b)
 (v : 0≤p) (u : p≤q) : a*p≤b*q := by
 exact Int.le_trans (Int.mul_le_mul_of_nonneg_right j v)
   (Int.mul_le_mul_of_nonneg_left u (Int.le_trans h j))
theorem entropyCap (m r s : Int) (h : r≤m) (p : m>0) (j : s≤25*r) : s<36*m := by omega
theorem oscillatorRates (n k : Int) : (n+1)*k-n*k=k := by norm172
theorem oscillatorVariance (n k : Int) :
 (n+1)*k + n*k = (n+n+1)*k := by norm172
theorem productBudget (u v : Int) (p : 0<v) (h : u*v≤v) : u≤1 := by
 apply Int.le_of_mul_le_mul_right _ p
 simpa only [Int.one_mul] using h
#print axioms pairVertex
#print axioms endVertex
#print axioms heatKinetic
#print axioms segmentWard
#print axioms totalWard
#print axioms stopDeficit
#print axioms softWeight
#print axioms oppositeRays
#print axioms powerDecomposition
#print axioms pairVariance
#print axioms coherentLimit
#print axioms parallelZero
#print axioms quadrupole
#print axioms fdtSandwich
#print axioms dissipative
#print axioms gaussianWork
#print axioms drivenClock
#print axioms gapBound
#print axioms budget
#print axioms markBalance
#print axioms clockDeficit
#print axioms renewalSecond
#print axioms renewalThird
#print axioms thirdUnique
#print axioms waitCovariance
#print axioms memoryGap
#print axioms nullsCount
#print axioms residualCost
#print axioms timeScale
#print axioms commonTransfer
#print axioms twoStepCurrent
#print axioms sumPair
#print axioms splitForm
#print axioms transposeForm
#print axioms workVariance
#print axioms integralFT
#print axioms bathDefect
#print axioms gaussCondition
#print axioms poissonIFT
#print axioms firstLaw
#print axioms clausius
#print axioms tiltIdentity
#print axioms convergence
#print axioms sumLower
#print axioms insertRoute
#print axioms diracFactor
#print axioms phaseObstruction
#print axioms signedPulse
#print axioms sqNonneg
#print axioms diagonalRow
#print axioms detPair
#print axioms rankBudget
#print axioms hadamardStep
#print axioms entropyCap
#print axioms oscillatorRates
#print axioms oscillatorVariance
#print axioms productBudget
end Transport
