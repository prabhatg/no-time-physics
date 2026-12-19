; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun k () Real)
(assert
 (= b 0.0))
(assert
 (let ((?x1393 (* b k)))
(and (distinct ?x1393 0.0) true)))
(check-sat)
