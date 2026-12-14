import Std
namespace FiniteRods
-- Sequences indexed by n. A term has a coefficient and its geometric ratio.
def eval (p : List (Int × Int)) (n : Nat) : Int :=
  match p with
  | [] => 0
  | (c,r)::ys => c * r^n + eval ys n

def kill (a : Int) (p : List (Int × Int)) :=
  p.map (fun cr => (cr.1*(cr.2-a),cr.2))

theorem shifted (a : Int) (p : List (Int × Int)) (n : Nat) :
    eval (kill a p) n = eval p (n+1) - a*eval p n := by
  induction p with
  | nil => simp [eval,kill]
  | cons t tail ih =>
    rcases t with ⟨c,r⟩
    change c*(r-a)*r^n + eval (kill a tail) n =
      c*r^(n+1)+eval tail (n+1)-a*(c*r^n+eval tail n)
    rw [ih, Int.pow_succ, Int.mul_sub, Int.sub_mul, Int.mul_add]
    rw [show c*r*r^n=c*(r^n*r) by ac_rfl, show c*a*r^n=a*(c*r^n) by ac_rfl]
    omega

-- A distinct leading term cannot cancel in all the first length+1 moments.
theorem isolate (tail : List (Int × Int)) (c r : Int)
    (distinct : ∀ t ∈ tail, r ≠ t.2)
    (zero : ∀ n : Nat, n ≤ tail.length → eval ((c,r)::tail) n = 0) : c=0 := by
  generalize eq : tail.length = k at *
  induction k generalizing tail c with
  | zero =>
    have e:=zero 0 (by omega)
    have emp := List.eq_nil_of_length_eq_zero eq
    simpa [emp,eval] using e
  | succ k ih =>
    obtain ⟨h,t,rfl⟩ := List.exists_cons_of_ne_nil (show tail ≠ [] from by intro hh; simp [hh] at eq)
    simp at eq
    rcases h with ⟨b,a⟩
    have ne : r ≠ a := distinct (b,a) (by simp)
    have d : ∀ y ∈ kill a t, r ≠ y.2 := by
      intro y hy
      obtain ⟨z,hz,rfl⟩ := List.mem_map.mp hy
      exact distinct z (by simp [hz])
    have v : ∀ n : Nat, n ≤ (kill a t).length →
        eval ((c*(r-a),r)::kill a t) n=0 := by
      intro n hn
      simp only [kill,List.length_map] at hn
      have q:=shifted a ((c,r)::(b,a)::t) n
      rw [zero (n+1) (by omega),zero n (by omega)] at q
      change eval ((c*(r-a),r)::(b*(a-a),a)::kill a t) n = _ at q
      simpa only [eval,Int.sub_self,Int.mul_zero,Int.zero_mul,Int.zero_add] using q
    have hmul : c*(r-a)=0 := by
      have len : (kill a t).length = k := by simp [kill,eq]
      rw [len] at v
      exact ih (kill a t) (c*(r-a)) d len v
    rcases Int.mul_eq_zero.mp hmul with u|u <;> omega
#print axioms shifted
#print axioms isolate
end FiniteRods
