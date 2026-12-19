; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Real)
(declare-fun u () Real)
(assert
 (> k 0.0))
(assert
 (= u (- 1.0 k)))
(assert
 (and (distinct (+ (+ (* u u) (* k k)) (* (* 2.0 u) k)) 1.0) true))
(check-sat)
