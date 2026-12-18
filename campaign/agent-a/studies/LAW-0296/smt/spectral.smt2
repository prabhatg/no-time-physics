; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(declare-fun c () Real)
(declare-fun x () Real)
(assert
 (< r 0.0))
(assert
 (> c 0.0))
(assert
 (> x 0.0))
(assert
 (>= (* (* c x) r) 0.0))
(check-sat)
