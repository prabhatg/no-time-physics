; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun t () Real)
(assert
 (= x 2.0))
(assert
 (= y 1.0))
(assert
 (= t 3.0))
(assert
 (and (distinct (+ (* x y) (* t y)) (* x (+ y t))) true))
(check-sat)
