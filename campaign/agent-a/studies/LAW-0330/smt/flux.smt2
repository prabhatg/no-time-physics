; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun z () Real)
(declare-fun x () Real)
(declare-fun v () Real)
(declare-fun p () Real)
(declare-fun q () Real)
(assert
 (= p (/ (* (+ v x) (- z y)) 2.0)))
(assert
 (= q (/ (* (+ x v) (- y z)) 2.0)))
(assert
 (let ((?x69 (+ p q)))
(and (distinct ?x69 0.0) true)))
(check-sat)
