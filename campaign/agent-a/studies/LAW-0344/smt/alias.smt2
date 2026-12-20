; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (= (* 2.0 x) 1.0))
(assert
 (= (* 2.0 y) 5.0))
(assert
 (= (* 4.0 a) 3.0))
(assert
 (= (* 4.0 b) 1.0))
(assert
 (= (+ (* a x) (* b y)) 1.0))
(assert
 (= (+ a b) 1.0))
(check-sat)
