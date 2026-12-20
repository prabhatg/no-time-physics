; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= (* 3.0 y) (+ (* 2.0 x) (* x x))))
(assert
 (and (distinct (* 3.0 (- 1.0 y)) (* (- 1.0 x) (+ 3.0 x))) true))
(check-sat)
