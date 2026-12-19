; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= (* x x) 3.0))
(assert
 (= y (- (* 2.0 x) 3.0)))
(assert
 (and (distinct (^ (+ 1.0 y) 2.0) (* 4.0 (- 1.0 y))) true))
(check-sat)
