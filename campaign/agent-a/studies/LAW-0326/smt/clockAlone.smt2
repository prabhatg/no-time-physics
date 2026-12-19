; benchmark generated from python API
(set-info :status unknown)
(declare-fun g () Real)
(declare-fun r () Real)
(declare-fun t () Real)
(declare-fun u () Real)
(declare-fun s () Real)
(assert
 (= g 1.0))
(assert
 (= r 1.0))
(assert
 (= t 0.0))
(assert
 (= (+ s u) 1.0))
(assert
 (> s 0.0))
(assert
 (> u 0.0))
(assert
 (and (distinct r s) true))
(check-sat)
