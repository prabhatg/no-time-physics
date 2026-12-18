; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (= (+ (* x x) (* y y)) 1.0))
(assert
 (and (distinct (+ (* x x) (^ (- 1.0 y) 2.0)) (* 2.0 (- 1.0 y))) true))
(check-sat)
