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
 (> y 0.0))
(assert
 (and (distinct (* (* (* (* a x) (* a y)) b) b) (* (* (* (* b y) (* b x)) a) a)) true))
(check-sat)
