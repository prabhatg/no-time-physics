import Std
namespace Transfer
-- Additive transport labels are log(E_out/E_in), in arbitrary integer units.
variable {V : Type}
inductive Path (edge : V → V → Int → Prop) (start : V) : V → Int → Prop where
  | nil : Path edge start start 0
  | snoc {u v : V} {a b : Int} :
      Path edge start u a → edge u v b → Path edge start v (a+b)

variable {E : V → V → Int → Prop} {o i j : V} {x y : Int}
def Potential (E : V → V → Int → Prop) (n : V → Int) : Prop :=
  ∀ u v w, E u v w → w = n u - n v

theorem append (h : Path E o i x) (g : Path E i j y) : Path E o j (x+y) := by
  induction g with
  | nil => simpa using h
  | snoc prev e ih => rw [← Int.add_assoc]; exact Path.snoc ih e

theorem reverse (symm : ∀ u v w, E u v w → E v u (-w))
    (h : Path E o i x) : Path E i o (-x) := by
  induction h with
  | nil => simp; exact Path.nil
  | @snoc u v a b p e ih =>
    have s : Path E v u (0 + -b) := Path.snoc Path.nil (symm _ _ _ e)
    rw [show -(a+b) = (0 + -b) + -a by omega]
    exact append s ih

theorem telescope {n : V → Int} (p : Potential E n) (h : Path E o i x) :
    x = n o - n i := by
  induction h with
  | nil => omega
  | snoc prev e ih => have := p _ _ _ e; omega

theorem cycles {n : V → Int} (p : Potential E n) (h : Path E o o x) : x = 0 := by
  have := telescope p h
  omega

theorem common (symm : ∀ u v w, E u v w → E v u (-w))
    (closed : ∀ a, Path E o o a → a = 0)
    (h : Path E o i x) (k : Path E o i y) : x=y := by
  have := closed _ (append h (reverse symm k))
  omega

theorem reconstruct (symm : ∀ u v w, E u v w → E v u (-w))
    (reach : ∀ v, ∃ w, Path E o v w) :
    (∀ a, Path E o o a → a = 0) ↔ ∃ n, Potential E n := by
  constructor
  · intro closed
    let t (v : V) := Classical.choose (reach v)
    have good (v : V) : Path E o v (t v) := Classical.choose_spec (reach v)
    refine ⟨fun v => -t v, ?_⟩
    intro u v w h
    have q : t u + w = t v := common symm closed (Path.snoc (good u) h) (good v)
    dsimp
    omega
  · rintro ⟨n,p⟩ a h
    exact cycles p h

theorem uniqueness (reach : ∀ v, ∃ w, Path E o v w)
    {m n : V → Int} (p : Potential E n) (q : Potential E m) (v : V) :
    n v - m v = n o - m o := by
  obtain ⟨w,h⟩ := reach v
  have := telescope p h
  have := telescope q h
  omega

theorem calibrated (reach : ∀ v, ∃ w, Path E o v w)
    {m n : V → Int} (p : Potential E n) (q : Potential E m)
    (a : n o = m o) : n=m := by
  funext v
  have := uniqueness reach p q v
  omega

theorem upper (x : Nat → Int) (b : Int) (k : Nat)
    (localBound : ∀ j, j<k → x (j+1)-x j ≤ b) : x k-x 0 ≤ (k:Int)*b := by
  induction k with
  | zero => simp
  | succ k ih =>
    have u := ih (fun j hj => localBound j (by omega))
    have v := localBound k (by omega)
    rw [Int.natCast_succ, Int.add_mul, Int.one_mul]
    omega

theorem sharp (a b : Int) (k : Nat) :
    ((a+((k+1:Nat):Int)*b)-(a+(k:Int)*b) = b) ∧
    (a+(k:Int)*b)-a=(k:Int)*b := by
  rw [Int.natCast_succ, Int.add_mul, Int.one_mul]
  omega

theorem indistinguishable (f g y : Nat → Int) (b : Int) (k : Nat)
    (f0 : f 0=g 0)
    (first : ∀ j, j<k → f (j+1)-f j-y j ≤ b)
    (second : ∀ j, j<k → y j-(g (j+1)-g j) ≤ b) :
    f k - g k ≤ (k:Int)*(b+b) := by
  have h := upper (fun i => f i-g i) (b+b) k (by
    intro j hj
    have := first j hj
    have := second j hj
    dsimp
    omega)
  dsimp at h
  omega

theorem split (a b c d : Int) : (a+c)+(b+d-c)=a+b+d := by omega
theorem switchOff (a b v : Int) (eq : a+b+v=0) : a+b = -v := by omega
theorem commonUpdate {S A : Type} (f g : S → A → S)
    (eq : ∀ s a, f s a = g s a) (xs : List A) (s : S) :
    xs.foldl f s = xs.foldl g s := by
  induction xs generalizing s with
  | nil => rfl
  | cons a t ih => simp [eq,ih]

theorem invisible {S : Type} (f g : S → S) (P : S → Prop)
    (inv : ∀ s, P s → P (f s)) (agree : ∀ s, P s → f s=g s)
    (s : S) (good : P s) (k : Nat) :
    Nat.repeat f k s = Nat.repeat g k s := by
  induction k generalizing s with
  | zero => rfl
  | succ k ih =>
    simp only [Nat.repeat]
    rw [← ih s good]
    apply agree
    clear ih
    induction k with
    | zero => exact good
    | succ k hk => exact inv _ hk

theorem nullity (n rank k sym : Nat) (dims : rank+k=n)
    (minor : rank+sym ≥ n) (indep : k≥sym) : k=sym := by omega

#print axioms append
#print axioms reverse
#print axioms telescope
#print axioms cycles
#print axioms common
#print axioms reconstruct
#print axioms uniqueness
#print axioms calibrated
#print axioms upper
#print axioms sharp
#print axioms indistinguishable
#print axioms split
#print axioms switchOff
#print axioms commonUpdate
#print axioms invisible
#print axioms nullity
end Transfer
