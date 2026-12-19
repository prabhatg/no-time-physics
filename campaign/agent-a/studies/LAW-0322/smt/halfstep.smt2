; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= (/ 2.0 3.0) x))
(assert
 (= y (- x)))
(assert
 (= (- (* (* 2.0 x) x) 1.0) (- (* (* 2.0 y) y) 1.0)))
(assert
 (and (distinct x y) true))
(check-sat)
