; benchmark generated from python API
(set-info :status unknown)
(declare-fun q () Real)
(declare-fun p () Real)
(assert
 (= (* p (- 1.0 p)) (* q (- 1.0 q))))
(assert
 (and (distinct p q) true))
(assert
 (let ((?x54 (+ p q)))
(and (distinct ?x54 1.0) true)))
(check-sat)
