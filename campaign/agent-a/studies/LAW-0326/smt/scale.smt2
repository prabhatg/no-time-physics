; benchmark generated from python API
(set-info :status unknown)
(declare-fun g () Real)
(declare-fun k () Real)
(declare-fun r () Real)
(declare-fun t () Real)
(declare-fun s () Real)
(declare-fun u () Real)
(assert
 (= g 1.0))
(assert
 (= k 2.0))
(assert
 (= r 1.0))
(assert
 (= t 1.0))
(assert
 (= (* g r) (* k s)))
(assert
 (= (* g t) (* k u)))
(assert
 (and (distinct r s) true))
(check-sat)
