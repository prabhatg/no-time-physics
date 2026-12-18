; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun c () Real)
(declare-fun a () Real)
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (> (* (* (* (* 2.0 a) c) x) y) (+ (* (* (* y y) a) a) (* (* (* x x) c) c))))
(check-sat)
