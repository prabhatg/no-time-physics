; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= (+ (* x x) (* y y)) x))
(assert
 (and (distinct (+ (^ (- (* 2.0 x) 1.0) 2.0) (* (* 4.0 y) y)) 1.0) true))
(check-sat)
