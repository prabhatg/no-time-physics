; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (> r 0.0))
(assert
 (> x y))
(assert
 (> y 0.0))
(assert
 (<= (* (* r x) x) (* (* r y) y)))
(check-sat)
