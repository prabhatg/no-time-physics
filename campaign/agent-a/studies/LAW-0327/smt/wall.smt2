; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun q () Real)
(assert
 (= p 1.0))
(assert
 (= q (- 1.0)))
(assert
 (and (distinct p 0.0) true))
(assert
 (= (+ p q) 0.0))
(check-sat)
