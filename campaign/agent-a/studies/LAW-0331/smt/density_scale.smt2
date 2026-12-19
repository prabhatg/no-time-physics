; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(declare-fun p () Real)
(declare-fun r () Real)
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (> z 0.0))
(assert
 (= (* p x) y))
(assert
 (let ((?x98 (* x x)))
 (= (* (* r z) z) ?x98)))
(assert
 (let ((?x34 (* y y)))
(and (distinct (* (* (* (* p p) r) z) z) ?x34) true)))
(check-sat)
