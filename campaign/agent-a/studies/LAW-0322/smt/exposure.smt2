; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (= (* x y) 1.0))
(assert
 (= x 2.0))
(assert
 (and (distinct (/ 1.0 2.0) y) true))
(check-sat)
