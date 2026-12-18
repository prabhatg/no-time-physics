; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(declare-fun x () Real)
(declare-fun w () Real)
(declare-fun y () Real)
(assert
 (> r 0.0))
(assert
 (> x 0.0))
(assert
 (>= w 0.0))
(assert
 (= (* (* 2.0 (+ 1.0 (* r x))) (- y x)) (* (- r) (+ (* x x) w))))
(assert
 (>= y x))
(check-sat)
