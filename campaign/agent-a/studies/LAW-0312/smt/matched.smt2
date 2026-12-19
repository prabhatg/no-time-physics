; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun r () Real)
(declare-fun k () Real)
(assert
 (> a 0.0))
(assert
 (= b a))
(assert
 (let ((?x70 (* 2.0 a)))
 (= r ?x70)))
(assert
 (let ((?x132 (* r r)))
 (= (* (* (* 4.0 a) b) k) ?x132)))
(assert
 (and (distinct k 1.0) true))
(check-sat)
