import Std

def L : Nat → Nat
  | 0 => 0
  | i+1 => L i + 5*i^4

theorem bracket (i : Nat) : L i ≤ i^5 ∧ i^5 ≤ L i + 5*i^4 := by
  induction i with
  | zero => decide
  | succ i ih =>
    have h : 5*i^4+i^5 ≤ (i+1)^5 ∧ (i+1)^5 ≤ i^5+5*(i+1)^4 := by
      simp only [Nat.pow_succ, Nat.pow_zero, Nat.mul_add, Nat.add_mul,
        Nat.mul_one, Nat.one_mul, Nat.mul_assoc]
      omega
    rw [L]
    omega

-- After scaling by N^5 the width is 5/N. The mesh can beat any target.
theorem narrow (i k : Nat) (h : 5*k ≤ i) : 5*i^4*k ≤ i^5 := by
  rw [Nat.mul_right_comm, Nat.pow_succ i 4, Nat.mul_comm (i^4) i]
  exact Nat.mul_le_mul_right _ h

-- Scaled root x/n in [0,1]. 2(1+x+...+x^4)/(1+x) ≤ 5.
theorem tailD (x n : Nat) (h : x ≤ n) :
    2*(n^4+x*n^3+x^2*n^2+x^3*n+x^4) ≤ 5*(n^4+x*n^3) := by
  have a : x*n^3 ≤ n^4 := by
    rw [Nat.pow_succ n 3, Nat.mul_comm (n^3) n]
    exact Nat.mul_le_mul_right _ h
  have b : x^2*n^2 ≤ x*n^3 := by
    rw [Nat.pow_succ x 1, Nat.pow_one, Nat.mul_assoc, Nat.pow_succ n 2, Nat.mul_comm (n^2) n]
    exact Nat.mul_le_mul_left _ (Nat.mul_le_mul_right _ h)
  have c : x^3*n ≤ x^2*n^2 := by
    rw [Nat.pow_succ x 2, Nat.mul_assoc, Nat.pow_two n]
    exact Nat.mul_le_mul_left _ (Nat.mul_le_mul_right _ h)
  have d : x^4 ≤ x^3*n := by
    rw [Nat.pow_succ x 3]
    exact Nat.mul_le_mul_left _ h
  omega

theorem tailRatio (x y n : Nat) (h : y ≤ x) (k : x ≤ n) :
    2*(y*y) ≤ (x+y)*n := by
  have a := Nat.mul_le_mul h (Nat.le_trans h k)
  have b := Nat.mul_le_mul_left y (Nat.le_trans h k)
  rw [Nat.add_mul]
  omega

-- F[x,y] = x²+xy+y²+1−1/((1+x)(1+y)).
theorem slope (x y n : Nat) (h : y ≤ x) (k : x ≤ n) :
    4*((x*x+x*y+y*y+n*n)*((n+x)*(n+y))) ≤
    15*(n*n*((n+x)*(n+y)))+4*(n*n*(n*n)) := by
  have l := Nat.le_trans h k
  have a := Nat.mul_le_mul k k
  have b := Nat.mul_le_mul k l
  have c := Nat.mul_le_mul l l
  have d : x*x+x*y+y*y+n*n ≤ 4*(n*n) := by omega
  have e := Nat.mul_le_mul_right ((n+x)*(n+y)) d
  have f := Nat.mul_le_mul (Nat.add_le_add_left k n) (Nat.add_le_add_left l n)
  have g := Nat.mul_le_mul_left (n*n) f
  simp only [Nat.mul_add, Nat.add_mul] at g
  rw [Nat.mul_assoc 4] at e
  simp only [Nat.mul_add, Nat.add_mul] at e ⊢
  omega

-- A*XY = F(x)+ y² F[x,y]/(x+y). Rescale to a common denominator.
theorem tailA (f r s n : Nat) (p : 2*f ≤ 5*n) (q : 2*r ≤ n)
    (h : 4*s ≤ 15*n) : 8*(f*n+r*s) ≤ 35*(n*n) := by
  have a := Nat.mul_le_mul_right n p
  have b := Nat.mul_le_mul q h
  rw [Nat.mul_assoc 2, Nat.mul_assoc 5] at a
  rw [Nat.mul_mul_mul_comm, Nat.mul_comm n (15*n), Nat.mul_assoc 15] at b
  omega
#print axioms bracket
#print axioms narrow
#print axioms tailA

-- Equality as a cut. Any rational gap j/k compatible with every partition is zero.
theorem unique_gap (j k : Nat) (kpos : 0 < k)
    (h : ∀ i : Nat, 0 < i → j*i ≤ 5*k) : j = 0 := by
  apply Classical.byContradiction
  intro hj
  have hj' : 1 ≤ j := by omega
  have a := Nat.mul_le_mul_right (5*k+1) hj'
  have b := h (5*k+1) (by omega)
  rw [Nat.one_mul] at a
  omega
#print axioms unique_gap
#print axioms tailD
#print axioms tailRatio
#print axioms slope

-- Equal denominator n. Each pair is (weight, scaled tail).
theorem weighted_bound (xs : List (Nat × Nat)) (a b n : Nat)
    (h : ∀ p ∈ xs, a*p.2 ≤ b*n) :
    a*(xs.map (fun p => p.1*p.2)).sum ≤ b*n*(xs.map Prod.fst).sum := by
  induction xs with
  | nil => simp
  | cons p xs ih =>
    have t := Nat.mul_le_mul_right p.1 (h p (by simp))
    rw [Nat.mul_assoc a, Nat.mul_comm p.2 p.1] at t
    have g := ih (by intro q hq; exact h q (by simp [hq]))
    simp only [List.map_cons,List.sum_cons,Nat.mul_add]
    exact Nat.add_le_add t g
#print axioms weighted_bound
