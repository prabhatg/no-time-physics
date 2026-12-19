; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (> (* (* (^ (+ x y) 2.0) a) b) (* (+ (* (* a x) x) (* (* b y) y)) (+ a b))))
(check-sat)
