; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (= x y))
(assert
 (= (- (* x x) (* y y)) 0.0))
(assert
 (> x 1000000.0))
(check-sat)
