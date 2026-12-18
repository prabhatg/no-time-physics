; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun x () Real)
(declare-fun p () Real)
(assert
 (> t 0.0))
(assert
 (let ((?x54 (* x x)))
 (<= (* (* t t) p) ?x54)))
(assert
 (> p (^ (/ x t) 2.0)))
(check-sat)
