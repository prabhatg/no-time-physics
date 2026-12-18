; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= x 1.0))
(assert
 (= y 0.0))
(assert
 (= (+ (* x x) (* y y)) 1.0))
(assert
 (and (distinct x y) true))
(check-sat)
