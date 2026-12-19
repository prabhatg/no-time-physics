; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun r () Real)
(declare-fun y () Real)
(declare-fun a () Real)
(assert
 (> x 0.0))
(assert
 (> r 0.0))
(assert
 (let ((?x96 (* (* y x) x)))
 (= ?x96 r)))
(assert
 (and (distinct (* (* (* y x) x) a) (* r a)) true))
(check-sat)
