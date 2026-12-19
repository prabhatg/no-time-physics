; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(declare-fun t () Real)
(declare-fun u () Real)
(assert
 (= r 1.0))
(assert
 (= t 1.0))
(assert
 (= u (- 1.0)))
(assert
 (= (+ t u) 0.0))
(assert
 (> (^ (- t u) 2.0) 0.0))
(check-sat)
