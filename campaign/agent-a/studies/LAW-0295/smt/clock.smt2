; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun f () Real)
(assert
 (= t 1.0))
(assert
 (> f 0.0))
(assert
 (let ((?x50 (* f t)))
 (= (* (* 2.0 f) (/ t 2.0)) ?x50)))
(assert
 (let ((?x127 (/ t 2.0)))
(and (distinct t ?x127) true)))
(check-sat)
