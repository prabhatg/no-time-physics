; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(assert
 (> p 0.0))
(assert
 (> (/ 1.0 100.0) p))
(assert
 (let ((?x69 (* p p)))
(> (/ 1.0 250000.0) ?x69)))
(check-sat)
