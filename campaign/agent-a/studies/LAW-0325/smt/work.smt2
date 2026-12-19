; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (> c 0.0))
(assert
 (= (+ (* x x) (* y y)) 1.0))
(assert
 (< (* c (- 1.0 x)) 0.0))
(check-sat)
