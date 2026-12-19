; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (< a b))
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (< x y))
(assert
 (< (* (+ 1.0 a) x) y))
(assert
 (> (* (+ 1.0 b) x) y))
(check-sat)
