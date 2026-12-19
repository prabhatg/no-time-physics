; benchmark generated from python API
(set-info :status unknown)
(declare-fun m () Real)
(declare-fun k () Real)
(declare-fun e () Real)
(declare-fun p () Real)
(assert
 (> m 0.0))
(assert
 (let ((?x772 (+ e k)))
 (<= (* (* 2.0 m) p) ?x772)))
(assert
 (let ((?x772 (+ e k)))
(> (* (* p 2.0) m) ?x772)))
(check-sat)
