; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(declare-fun c () Real)
(assert
 (= r 1.0))
(assert
 (= (/ 1873.0 2673.0) c))
(assert
 (and (distinct r c) true))
(check-sat)
