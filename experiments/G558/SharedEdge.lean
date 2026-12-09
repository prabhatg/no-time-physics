namespace ClosedFlux
theorem outer_holonomy {G : Type} (op : G → G → G) (one : G)
    (assoc : ∀ a b c, op (op a b) c = op a (op b c))
    (rightOne : ∀ a, op a one = a)
    (a b t : G) (involutive : op t t = one) :
    op (op a t) (op t b) = op a b := by
  calc
    op (op a t) (op t b) = op (op (op a t) t) b := (assoc (op a t) t b).symm
    _ = op (op a (op t t)) b := by rw [assoc a t t]
    _ = op a b := by rw [involutive, rightOne]
#print axioms outer_holonomy
end ClosedFlux
