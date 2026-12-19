; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun b () Real)
(declare-fun x () Real)
(declare-fun a () Real)
(assert
 (= (+ (* a x) (* b y)) 0.0))
(assert
 (< (+ (^ (+ a x) 2.0) (^ (+ b y) 2.0)) (+ (* a a) (* b b))))
(check-sat)
