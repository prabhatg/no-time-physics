import Std
namespace Bubble
-- Algebra over an arbitrary scalar. The two integral maps need no assumed
-- symmetry; only substitution by the stated on-shell Jacobian is required.
variable {F T : Type} [Mul F] [Add F] [Sub F]

omit [Sub F] in
theorem twoOrders (u v f b M S one : F)
    (comm : ∀ x y : F, x * y = y * x)
    (assoc : ∀ x y z : F, x * y * z = x * (y * z))
    (dist : ∀ x y z : F, x * (y + z) = x * y + x * z)
    (unit : ∀ x : F, x * one = x)
    (dbl : ∀ x y : F, x+x=y+y → x=y)
    (sum : v + u = S + S)
    (forward : M*(u*f)+M*(u*f) = one)
    (backward : M*(v*b)+M*(v*b) = one)
    (shuffle : ∀ w x y z : F, (w+x)+(y+z)=(w+y)+(x+z)) :
    M * (u * v) * (f + b) = S := by
  have flip : ∀ a b c : F, a*(b*c)=b*(a*c) := by
    intro a b c
    rw [← assoc,comm a b,assoc]
  rw [assoc,dist,dist,assoc u v f,assoc u v b,flip u v f,flip M v,flip M u (v*b)]
  apply dbl
  rw [shuffle,← dist v,← dist u,forward,backward,unit,unit,sum]

-- D = 4 − (E²−P²)w, w=1−t². D = (S²−E²)w follows
-- from the on-shell scalar relation (S²−P²)w=4.
omit [Add F] in
theorem eliminateFrame (S2 P2 E2 w four : F)
    (mulSub : ∀ x y z : F, (x-y) * z = x*z-y*z)
    (tel : ∀ x y z : F, x - y - (z - y) = x - z)
    (shell : (S2-P2)*w=four) :
    (S2-E2)*w=four-(E2-P2)*w := by
  rw [← shell,mulSub,mulSub,mulSub,tel]

-- C = S/(2ab(S²−E²)), J = 2ab/(Sw). The two factors cancel
-- even if the integrations are completely arbitrary functionals.
omit [Add F] [Sub F] in
theorem density (S M H w one C J : F)
    (comm : ∀ x y : F, x * y = y * x)
    (assoc : ∀ x y z : F, x * y * z = x * (y * z))
    (cancel : ∀ x y : F, S*x=S*y → x=y)
    (nonzero : ∀ x y : F, M*x=M*y → x=y)
    (unit : ∀ x : F, x * one = x)
    (comb : M * H * C = S)
    (jac : S * w * J = M) :
    (H * w) * (C * J) = one := by
  apply cancel
  apply nonzero
  calc
    M * (S * (H * w * (C * J))) = M * (H * (C * (S * w * J))) := by
      simp only [assoc]
      have flip : ∀ a b c : F, a * (b*c) = b * (a*c) := by
        intro a b c
        rw [← assoc,comm a b,assoc]
      rw [flip S H,flip w C,flip S C]
    _ = M * S := by rw [jac,← assoc H,← assoc,← assoc,comb,comm S M]
    _ = M * (S * one) := by rw [unit]

-- Any common-mass collection of frames, with the integral over q on the
-- left and the t integral on the right. Q and T need not coincide.
omit [Add F] in
theorem invariantBubble {Q Frame : Type}
    (I : (Q → F) → F) (A : (T → F) → F) (q : Frame → T → Q)
    (C : Frame → Q → F) (S M H J : Frame → T → F)
    (w : T → F) (one four s : F) (u v : Frame)
    (comm : ∀ x y : F, x*y=y*x)
    (assoc : ∀ x y z : F, x*y*z=x*(y*z))
    (unit : ∀ x : F, x * one = x)
    (subst : ∀ r, I (C r) = A (fun t => C r (q r t) * J r t))
    (shell : ∀ r t, H r t * w t = four - s*w t)
    (nonzero : ∀ r t d, d = S r t ∨ d = M r t ∨ d = four - s*w t →
      ∀ x y, d*x=d*y → x=y)
    (combined : ∀ r t, M r t * H r t * C r (q r t) = S r t)
    (jac : ∀ r t, S r t * w t * J r t = M r t) :
    I (C u) = I (C v) := by
  rw [subst,subst]
  apply congrArg A
  funext t
  have same (r : Frame) :
      (four - s*w t) * (C r (q r t) * J r t) = one := by
    rw [← shell r t]
    exact density _ _ _ _ _ _ _ comm assoc
      (nonzero r t _ (Or.inl rfl))
      (nonzero r t _ (Or.inr (Or.inl rfl))) unit (combined r t) (jac r t)
  exact nonzero u t _ (Or.inr (Or.inr rfl)) _ _ ((same u).trans (same v).symm)

-- No integrand invariance hypothesis. Supply on-shell energies, the two
-- denominators, and the change of variables independently in each frame.
theorem orderingsGiveInvariant {Q Frame : Type}
    (I : (Q → F) → F) (A : (T → F) → F) (q : Frame → T → Q)
    (f b : Frame → Q → F) (S M J : Frame → T → F)
    (E P : Frame → F)
    (w : T → F) (one four s : F) (u v : Frame)
    (comm : ∀ x y : F, x*y=y*x)
    (assoc : ∀ x y z : F, x*y*z=x*(y*z))
    (unit : ∀ x : F, x * one = x)
    (dist : ∀ x y z : F, x * (y + z) = x * y + x * z)
    (dbl : ∀ x y : F, x+x=y+y → x=y)
    (shuffle : ∀ w x y z : F, (w+x)+(y+z)=(w+y)+(x+z))
    (pm : ∀ x y : F, x+y+(x-y)=x+x)
    (squares : ∀ x y : F, (x-y)*(x+y) = x*x-y*y)
    (mulSub : ∀ x y z : F, (x-y) * z = x*z-y*z)
    (tel : ∀ x y z : F, x - y - (z - y) = x - z)
    (subst : ∀ r, I (fun k => f r k + b r k) =
      A (fun t => (f r (q r t) + b r (q r t)) * J r t))
    (nonzero : ∀ r t d, d = S r t ∨ d = M r t ∨ d = four - s*w t →
      ∀ x y, d*x=d*y → x=y)
    (forward : ∀ r t, let c := M r t * ((S r t - E r)*f r (q r t))
                      c+c=one)
    (backward : ∀ r t, let c := M r t * ((S r t + E r)*b r (q r t))
                       c+c=one)
    (mass : ∀ r, E r*E r-P r*P r=s)
    (shell : ∀ r t, (S r t*S r t-P r*P r)*w t=four)
    (jac : ∀ r t, S r t * w t * J r t = M r t) :
    I (fun k => f u k + b u k) = I (fun k => f v k + b v k) := by
  apply invariantBubble I A q (fun r k => f r k + b r k) S M
    (fun r t => (S r t-E r)*(S r t+E r)) J w one four s u v
    comm assoc unit subst _ nonzero _ jac
  · intro r t
    dsimp only
    rw [squares,← mass r]
    exact eliminateFrame _ _ _ _ _ mulSub tel (shell r t)
  · intro r t
    exact twoOrders _ _ _ _ _ _ _ comm assoc dist unit dbl (pm _ _)
      (forward r t) (backward r t) shuffle

#print axioms orderingsGiveInvariant
#print axioms twoOrders
#print axioms eliminateFrame
#print axioms density
#print axioms invariantBubble
end Bubble
