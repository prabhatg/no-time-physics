; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun q () Real)
(assert
 (> p 0.0))
(assert
 (> q 0.0))
(assert
 (and (distinct p q) true))
(assert
 (<= (^ (+ p q) 2.0) (* (* 4.0 p) q)))
(check-sat)
