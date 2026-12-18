; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun g () Real)
(declare-fun h () Real)
(assert
 (= x y))
(assert
 (= x (/ 7437.0 10000.0)))
(assert
 (= g 0.0))
(assert
 (= h (/ 7437.0 10000.0)))
(assert
 (and (distinct g h) true))
(check-sat)
