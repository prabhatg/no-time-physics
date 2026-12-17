import Std

-- Homogeneous quadratic polynomial with integer coefficients (clear denominators).
def form (a b c d e f x y z : Int) : Int :=
  a*x*x + b*y*y + c*z*z + d*x*y + e*x*z + f*y*z

theorem isotropic (a b c d e f k : Int)
    (ux : form a b c d e f 1 0 0 = k)
    (uy : form a b c d e f 0 1 0 = k)
    (uz : form a b c d e f 0 0 1 = k)
    (xy : form a b c d e f 1 1 0 = form a b c d e f 1 (-1) 0)
    (xz : form a b c d e f 1 0 1 = form a b c d e f 1 0 (-1))
    (yz : form a b c d e f 0 1 1 = form a b c d e f 0 1 (-1))
    (x y z : Int) :
    form a b c d e f x y z = k*x*x + k*y*y + k*z*z := by
  simp [form] at ux uy uz xy xz yz
  have hd : d = 0 := by omega
  have he : e = 0 := by omega
  have hf : f = 0 := by omega
  simp [form, hd, he, hf, ux, uy, uz]

theorem alias {R : Type} (read : R → Int) (r s : R) (same : r = s)
    (u v : Int) (different : u ≠ v) : read r ≠ u ∨ read s ≠ v := by
  by_cases h : read r = u
  · exact Or.inr (by rw [← same, h]; exact different)
  · exact Or.inl h

#print axioms isotropic
#print axioms alias
