; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun x () Real)
(assert
 (= a 0.0))
(assert
 (= b 1.0))
(assert
 (= x 1.0))
(assert
 (let ((?x68 (* x x)))
(and (distinct (* (* (* a a) x) x) ?x68) true)))
(check-sat)
