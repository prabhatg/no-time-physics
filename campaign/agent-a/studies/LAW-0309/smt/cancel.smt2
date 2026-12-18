; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun x () Real)
(assert
 (let ((?x78 (+ (* t (^ (- 2.0 t) 2.0)) (* (* (+ x t) t) (- 2.0 t)))))
(and (distinct (* (* (+ x 2.0) t) (- 2.0 t)) ?x78) true)))
(check-sat)
