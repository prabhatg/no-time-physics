; Paths returning to a common ring port with different windings have signed lifts
; u,v differing by at least a circumference L. Can their total word length be <L?
(set-logic QF_LIA)
(declare-const L Int)
(declare-const a Int)
(declare-const b Int)
(declare-const u Int)
(declare-const v Int)
(assert (and (> L 0) (>= a 0) (>= b 0) (<= (- a) u) (<= u a) (<= (- b) v) (<= v b)))
(assert (or (>= (- u v) L) (>= (- v u) L)))
(assert (< (+ a b) L))
(check-sat)
