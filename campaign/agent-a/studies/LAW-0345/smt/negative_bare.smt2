; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (> x 0.0))
(assert
 (let ((?x114 (* 12.0 x)))
(< ?x114 1.0)))
(check-sat)
