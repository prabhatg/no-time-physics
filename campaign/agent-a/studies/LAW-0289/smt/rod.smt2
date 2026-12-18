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
(and (distinct ?x228 (* (/ a 3.0) (* 3.0 b))) true)))
(check-sat)
