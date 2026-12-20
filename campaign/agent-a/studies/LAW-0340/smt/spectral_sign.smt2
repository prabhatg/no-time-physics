; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun y () Real)
(declare-fun u () Real)
(declare-fun v () Real)
(assert
 (> a 0.0))
(assert
 (> y 0.0))
(assert
 (> u 0.0))
(assert
 (> v 0.0))
(assert
 (<= (+ (* (* (* a a) y) v) (* (* a y) u)) 0.0))
(check-sat)
