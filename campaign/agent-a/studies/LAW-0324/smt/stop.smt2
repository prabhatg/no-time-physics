; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (> c 0.0))
(assert
 (let ((?x42 (/ a c)))
(and (distinct (/ (* (/ a b) b) c) ?x42) true)))
(check-sat)
