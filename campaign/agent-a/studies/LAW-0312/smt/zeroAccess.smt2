; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun r () Real)
(declare-fun k () Real)
(assert
 (= a b))
(assert
 (> b 0.0))
(assert
 (= r 0.0))
(assert
 (let ((?x132 (* r r)))
 (= (* (* (* 4.0 a) b) k) ?x132)))
(assert
 (= k 0.0))
(check-sat)
