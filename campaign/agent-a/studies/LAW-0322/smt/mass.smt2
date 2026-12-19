; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(assert
 (and (distinct t 0.0) true))
(assert
 (let ((?x1768 (* 256.0 (^ t 4.0))))
(and (distinct (^ (* 4.0 t) 4.0) ?x1768) true)))
(check-sat)
