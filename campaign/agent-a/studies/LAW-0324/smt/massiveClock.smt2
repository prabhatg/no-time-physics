; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun r () Real)
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (> r 0.0))
(assert
 (= (* (* (* r r) a) a) (* (* (* r r) b) b)))
(assert
 (= (* (* (* a a) y) y) (* (* (* b b) x) x)))
(assert
 (or (and (distinct a b) true) (and (distinct x y) true)))
(check-sat)
