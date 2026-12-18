; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (= (+ x y) 1.0))
(assert
 (and (distinct (+ (+ (* x x) (* (* 2.0 x) y)) (* y y)) 1.0) true))
(check-sat)
