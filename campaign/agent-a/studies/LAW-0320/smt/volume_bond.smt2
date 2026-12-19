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
 (and (distinct (* (* a b) (* x y)) (* (* a x) (* b y))) true))
(check-sat)
