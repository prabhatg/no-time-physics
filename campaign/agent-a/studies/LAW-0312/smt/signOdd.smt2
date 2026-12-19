; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (> a b))
(assert
 (> b 0.0))
(assert
 (let ((?x104 (* a a)))
(< (+ ?x104 (* (* 4.0 b) b)) ?x104)))
(check-sat)
