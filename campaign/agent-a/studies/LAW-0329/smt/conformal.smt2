; benchmark generated from python API
(set-info :status unknown)
(declare-fun g () Real)
(declare-fun x () Real)
(assert
 (> g 0.0))
(assert
 (<= x 0.0))
(assert
 (> (* (* g g) x) 0.0))
(check-sat)
