import Std

namespace Front

-- A centered radial impulse changes no local angular momentum.
theorem charge (x y p q u : Int) :
    x*(q-u*y)-y*(p-u*x) = x*q-y*p := by
  simp only [Int.mul_sub, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
  omega

-- Summed +/- kick witnesses retarded propagation even without vacuum correlation.
theorem symmetric (g h f : Int) :
    (g-f*(h+h)+f*f*g)+(g+f*(h+h)+f*f*g)-g-g = f*f*g+f*f*g := by
  omega

theorem signal (g h f : Int) (hg : g>0) (hf : f ≠ 0) :
    g-f*(h+h)+f*f*g ≠ g ∨ g+f*(h+h)+f*f*g ≠ g := by
  have ff : f*f>0 := by
    by_cases e : f > 0
    · exact Int.mul_pos e e
    · have hn : -f>0 := by omega
      simpa only [Int.neg_mul_neg] using Int.mul_pos hn hn
  have t := Int.mul_pos ff hg
  omega

-- Supply the elementary scalar laws, so the certificate also applies to
-- irrational frequencies. Power uses left multiplication.
section
variable {R : Type} [Zero R] [OfNat R 1] [Add R] [Mul R] [Sub R]

structure Laws (R : Type) [Zero R] [OfNat R 1] [Add R] [Mul R] [Sub R] : Prop where
  addZero : ∀ x:R, x+0=x
  zeroAdd : ∀ x:R, 0+x=x
  subZero : ∀ x:R, x-0=x
  mulZero : ∀ x:R, x*0=0
  mulOne : ∀ x:R, x*1=x
  subSelf : ∀ x:R, x-x=0
  subSplit : ∀ a b c d:R, (a+b)-(c+d)=(a-c)+(b-d)
  mulSub : ∀ a b c:R, (a-b)*c=a*c-b*c
  mulAdd : ∀ a b c:R, a*(b+c)=a*b+a*c
  addMul : ∀ a b c:R, (a+b)*c=a*c+b*c
  commute : ∀ a b c:R, a*b*c=b*(a*c)
  associate : ∀ a b c:R, a*b*c=a*(b*c)
  cancel : ∀ x y w:R, x ≠ y → (x-y)*w=0 → w=0

def pow (x : R) : Nat → R
  | 0 => 1
  | n+1 => x * pow x n

-- Repeated binary record affinity with a third weight for erased trials.
def branching (a b c : R) : Nat → R
  | 0 => 1
  | n+1 => a*branching a b c n + b*branching a b c n + c*branching a b c n

theorem repeated (s : Laws R) (a b c : R) (n : Nat) :
    branching a b c n = pow (a+b+c) n := by
  induction n with
  | zero => rfl
  | succ n ih => rw [branching, ih, pow, s.addMul, s.addMul]

-- Finite power moments separate distinct eigenvalues.
def moment (n : Nat) : List (R × R) → R
  | [] => 0
  | z::l => z.2 * pow z.1 n + moment n l

theorem diff (s : Laws R) (x w j m k : R) (n : Nat) :
    (w*pow x (n+1)+m)-j*(w*pow x n+k) =
    (x-j)*w*pow x n+(m-j*k) := by
  rw [s.mulAdd,s.subSplit,s.mulSub,s.mulSub,pow,s.commute x,s.associate j]

theorem shifted (s : Laws R) (l : List (R × R)) (j : R) (n : Nat) :
    moment (n+1) l - j * moment n l =
      moment n (l.map fun z => (z.1,(z.1-j)*z.2)) := by
  induction l with
  | nil => simp [moment,s.mulZero,s.subZero]
  | cons a l ih => rw [moment,moment,diff s,ih,List.map_cons,moment]

theorem separate (s : Laws R) (d : Nat) (x w : R) (l : List (R × R))
    (bound : l.length = d)
    (distinct : ∀ z ∈ l, x ≠ z.1)
    (zero : ∀ n : Nat, n ≤ d → w*pow x n + moment n l = 0) : w=0 := by
  induction d generalizing l w with
  | zero =>
    simp at bound
    simpa [bound,moment,pow,s.mulOne,s.addZero] using zero 0 (by omega)
  | succ d ih =>
    cases l with
    | nil => simp at bound
    | cons a l =>
      apply s.cancel x a.1 w (distinct a (by simp))
      apply ih _ (l.map (fun z => (z.1,(z.1-a.1)*z.2)))
      · simpa using bound
      · intro z hz
        simp only [List.mem_map] at hz
        obtain ⟨b,hb,rfl⟩ := hz
        exact distinct b (by simp [hb])
      · intro n hn
        have step : (w*pow x (n+1)+moment (n+1) (a::l)) -
            a.1*(w*pow x n+moment n (a::l))=0 := by
          rw [zero _ (by omega), zero _ (by omega),s.mulZero,s.subZero]
        rw [diff s,moment,moment,diff s,s.subSelf,shifted s] at step
        have leftzero : ∀ x:R, (0:R)*x=0 := by
          intro u
          have h := s.mulSub 0 0 u
          rw [s.subSelf,s.subSelf] at h
          exact h
        rw [leftzero,leftzero,s.zeroAdd] at step
        exact step

end

#print axioms charge
#print axioms symmetric
#print axioms signal
#print axioms repeated
#print axioms shifted
#print axioms separate
end Front
