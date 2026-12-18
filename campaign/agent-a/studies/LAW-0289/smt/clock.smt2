; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (let ((?x228 (* a b)))
(and (distinct ?x228 (* (* 2.0 a) (/ b 2.0))) true)))
(check-sat)
