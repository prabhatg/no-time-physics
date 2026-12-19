; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(declare-fun t () Real)
(declare-fun u () Real)
(declare-fun v () Real)
(assert
 (= r 1.0))
(assert
 (= t 0.0))
(assert
 (= u (- 1.0)))
(assert
 (= v 0.0))
(assert
 (and (distinct (/ (+ 1.0 r) 2.0) (/ (+ 1.0 u) 2.0)) true))
(check-sat)
