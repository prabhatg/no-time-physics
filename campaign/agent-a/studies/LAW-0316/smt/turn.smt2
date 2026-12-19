; benchmark generated from python API
(set-info :status unknown)
(declare-fun f () Real)
(declare-fun m () Real)
(declare-fun r () Real)
(assert
 (> f 0.0))
(assert
 (let ((?x354 (* f r)))
 (= ?x354 m)))
(assert
 (let ((?x433 (* m r)))
(and (distinct (- (* (* 2.0 m) r) (* (* f r) r)) ?x433) true)))
(check-sat)
