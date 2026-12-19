; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (> x 0.0))
(assert
 (let ((?x127 (* x x)))
(= (* (* 2.0 x) x) ?x127)))
(check-sat)
