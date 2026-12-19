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
 (> x 0.0))
(assert
 (<= x 1.0))
(assert
 (> y 0.0))
(assert
 (<= y 1.0))
(assert
 (> (- 1.0 (* x y)) (+ (- 1.0 x) (- 1.0 y))))
(check-sat)
