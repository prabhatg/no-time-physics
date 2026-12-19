; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(declare-fun t () Real)
(assert
 (= r (- 1.0)))
(assert
 (= t 0.0))
(assert
 (= (+ (^ (+ 1.0 r) 2.0) (* t t)) 0.0))
(check-sat)
