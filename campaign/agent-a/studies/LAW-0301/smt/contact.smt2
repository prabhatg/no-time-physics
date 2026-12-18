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
 (let ((?x43928 (/ 1.0 b)))
 (let ((?x26 (+ a ?x43928)))
 (>= c ?x26))))
(assert
 (let ((?x43928 (/ 1.0 b)))
(let ((?x26 (+ a ?x43928)))
(< c ?x26))))
(check-sat)
