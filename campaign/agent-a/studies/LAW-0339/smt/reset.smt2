; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (and (distinct x y) true))
(assert
 (= (/ (+ (* x x) (* y y)) 2.0) (^ (/ (+ x y) 2.0) 2.0)))
(check-sat)
