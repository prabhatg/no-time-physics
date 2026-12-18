; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (= (- (* x x) (* y y)) 1.0))
(assert
 (= (* x y) 0.0))
(assert
 (= x 1.0))
(check-sat)
