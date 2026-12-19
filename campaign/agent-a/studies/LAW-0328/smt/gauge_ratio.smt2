; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> c 0.0))
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (= (* x b) a))
(assert
 (= (* (* y c) b) (* c a)))
(assert
 (and (distinct x y) true))
(check-sat)
