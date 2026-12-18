; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun w () Real)
(declare-fun r () Real)
(assert
 (= a 1.0))
(assert
 (= b 1.0))
(assert
 (= w 0.0))
(assert
 (let ((?x24 (* w w)))
 (= (* (* (* 4.0 a) b) r) ?x24)))
(assert
 (= r 0.0))
(check-sat)
