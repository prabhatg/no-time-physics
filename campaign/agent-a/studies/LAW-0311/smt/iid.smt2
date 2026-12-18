; benchmark generated from python API
(set-info :status unknown)
(declare-fun u () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> u 0.0))
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (= (* (* x y) u) 0.0))
(check-sat)
