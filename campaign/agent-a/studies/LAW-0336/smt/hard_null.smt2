; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (>= a 0.0))
(assert
 (< a b))
(assert
 (< b 1.0))
(assert
 (>= (- x y) (* b (+ x y))))
(assert
 (<= x (* y (+ 1.0 a))))
(check-sat)
