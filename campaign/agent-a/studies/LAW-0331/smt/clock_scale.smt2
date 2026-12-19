; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (= x 2.0))
(assert
 (= y 3.0))
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (= (* a x) 1.0))
(assert
 (= (* b y) 1.0))
(check-sat)
