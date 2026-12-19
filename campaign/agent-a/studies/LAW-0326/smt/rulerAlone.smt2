; benchmark generated from python API
(set-info :status unknown)
(declare-fun g () Real)
(declare-fun s () Real)
(declare-fun r () Real)
(declare-fun u () Real)
(declare-fun t () Real)
(assert
 (= g 1.0))
(assert
 (= r s))
(assert
 (= r 1.0))
(assert
 (= u (- 1.0)))
(assert
 (= t 0.0))
(assert
 (and (distinct t u) true))
(check-sat)
