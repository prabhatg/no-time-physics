import Std
namespace Clock
-- Energies and accumulated phases in discrete common units.
theorem deposit (h l n d : Int) (eq : h=l+d) : h+n=l+(n+d) := by omega
theorem noTop (u n d : Int) (pos : 0<d) (last : n=u) : u<n+d := by omega

theorem finiteShift (f : Nat → Int) (bound : Nat) (ends : ∀ j, bound ≤ j → f j=0)
    (fixed : ∀ j, f (j+1)=f j) : ∀ j, f j=0 := by
  have iter : ∀ j k, f (j+k)=f j := by
    intro j k
    induction k with
    | zero => rfl
    | succ k ih => rw [← Nat.add_assoc, fixed, ih]
  intro j
  rw [← iter j bound]
  exact ends _ (by omega)

-- Degenerate records cannot be merged by a blind reversible operation.
theorem blind {S : Type} (u v : S → S) (inv : ∀ s, v (u s)=s)
    (p q : S) (h : u p=u q) : p=q := by
  rw [← inv p, ← inv q, h]

-- Kinematic shift alignment at the two off-diagonal entries after partial transpose.
theorem cross (l i j : Int) :
    (l-1-i,l-1-j,(l-1)+1,l-1+0)=(l-1-i,l-1-j,l,l-1) := by
  simp
theorem diagonal (l s : Int) : (l-2-s,(l-2)+1)=(l-1-s-1,l-1) := by
  congr 1 <;> omega

-- Squared chord inequality and the failure of the omitted positive part.
theorem sq (v : Int) : 0 ≤ v*v := by
  by_cases h : v<0
  · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
  · exact Int.mul_nonneg (by omega) (by omega)

theorem chord (a b c : Int) :
    (a-c)*(a-c) ≤ 2*((a-b)*(a-b)+(b-c)*(b-c)) := by
  have pos := sq ((a-b)-(b-c))
  simp only [Int.mul_sub, Int.sub_mul, Int.mul_comm b a, Int.mul_comm c b, Int.mul_comm c a] at *
  omega

theorem hole (a b c : Int) (u : 0<a) (v : 0<c) (z : b=0) :
    b*b-a*c < 0 := by
  have pos:=Int.mul_pos u v
  rw [z,Int.zero_mul]
  omega

-- Two diagonal trace-norm allowances. The norm estimates are assumptions.
theorem combine (neg err p q : Int) (h : 2*neg ≤ p+q) (u : p≤err) (v : q≤err) :
    neg≤err := by omega
theorem reject (C N scale : Int) (s : 0<scale)
    (quality : 99*scale ≤ 100*C) (signal : scale ≤ 5*N)
    (budget : C*C+N*N ≤ scale*scale) : False := by
  have x:=Int.mul_le_mul_of_nonneg_right quality (show 0≤99*scale by omega)
  have y:=Int.mul_le_mul_of_nonneg_left quality (show 0≤100*C by omega)
  have a:=Int.mul_le_mul_of_nonneg_right signal (show 0≤scale by omega)
  have b:=Int.mul_le_mul_of_nonneg_left signal (show 0≤5*N by omega)
  have pos:=Int.mul_pos s s
  simp only [Int.mul_assoc, Int.mul_left_comm scale 99, Int.mul_left_comm scale 100, Int.mul_left_comm C 99,
     Int.mul_left_comm C 100, Int.mul_left_comm N 5] at x y a b
  omega

def mix (a b c d : Int) := d-b-c+a
theorem echo (a b c d : Int) :
    mix (a+d) (b+c) (c+b) (d+a)=2*mix a b c d := by unfold mix; omega
theorem cancel (a b w u : Int) (closed : a+w=b+u) : (a+w)+(b+u)=2*(a+w) := by omega
theorem zeroWork (a b w u : Int) (closed : a+w=b+u) : (b-a)+(u-w)=0 := by omega
theorem linearRival (a b c d : Int) (eq : d=b+c-a) : mix a b c d=0 := by unfold mix; omega

-- Any finite sequence of exactly energy-compatible gates movable past free motion.
theorem undo {S : Type} (move pulse back : S → S)
    (left : ∀ x, back (pulse x)=x) (comm : ∀ x, move (pulse x)=pulse (move x))
    (s : S) : back (move (pulse (move s)))=move (move s) := by rw [comm, left]

theorem compatible {S : Type} (move : S → S) (g : List (S → S))
    (h : ∀ f ∈ g, ∀ v, move (f v)=f (move v)) (s : S) :
    move (g.foldl (fun x f => f x) s) = g.foldl (fun x f => f x) (move s) := by
  induction g generalizing s with
  | nil => rfl
  | cons f fs ih =>
    simp only [List.foldl_cons]
    rw [ih (by intro v hv; exact h v (by simp [hv])), h f (by simp)]

#print axioms deposit
#print axioms noTop
#print axioms finiteShift
#print axioms blind
#print axioms cross
#print axioms diagonal
#print axioms sq
#print axioms chord
#print axioms hole
#print axioms combine
#print axioms reject
#print axioms echo
#print axioms cancel
#print axioms zeroWork
#print axioms linearRival
#print axioms undo
#print axioms compatible
end Clock
