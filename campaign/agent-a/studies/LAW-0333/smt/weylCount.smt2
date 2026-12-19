; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun x () Real)
(assert
 (> k 0.0))
(assert
 (> a 0.0))
(assert
 (let ((?x82 (* (* b k) k)))
 (= ?x82 a)))
(assert
 (let ((?x81 (* a x)))
(and (distinct (* (* (* b k) k) x) ?x81) true)))
(check-sat)
