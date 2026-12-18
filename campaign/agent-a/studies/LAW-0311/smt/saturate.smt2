; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun w () Real)
(assert
 (> a 0.0))
(assert
 (= b a))
(assert
 (let ((?x29 (* 2.0 a)))
 (= w ?x29)))
(assert
 (let ((?x30 (* w w)))
(and (distinct ?x30 (* (* 4.0 a) b)) true)))
(check-sat)
