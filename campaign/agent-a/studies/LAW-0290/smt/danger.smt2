; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= x (- 1.0)))
(assert
 (= y 1.0))
(assert
 (< (+ (+ (* x x) (* y y)) (* (* 3.0 x) y)) 0.0))
(check-sat)
