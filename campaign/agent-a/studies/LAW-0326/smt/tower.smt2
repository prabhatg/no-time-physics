; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(declare-fun g () Real)
(assert
 (> r 0.0))
(assert
 (let ((?x109 (* g r)))
 (>= ?x109 4.0)))
(assert
 (let ((?x124 (* (- 2.0) r)))
(> (- (* 2.0 r) (* (* g r) r)) ?x124)))
(check-sat)
