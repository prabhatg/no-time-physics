; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun w () Real)
(declare-fun r () Real)
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (let ((?x27 (* (* 4.0 a) b)))
 (let ((?x24 (* w w)))
 (<= ?x24 ?x27))))
(assert
 (let ((?x24 (* w w)))
 (= (* (* (* 4.0 a) b) r) ?x24)))
(assert
 (or (< r 0.0) (> r 1.0)))
(check-sat)
