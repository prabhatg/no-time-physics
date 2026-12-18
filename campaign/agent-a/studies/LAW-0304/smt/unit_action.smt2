; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(declare-fun k () Real)
(declare-fun e () Real)
(assert
 (>= r 1.0))
(assert
 (> k (/ 769.0 100.0)))
(assert
 (> e 0.0))
(assert
 (< e (/ 1.0 10.0)))
(assert
 (let ((?x41 (* 2.0 e)))
(= ?x41 (* (* k r) r))))
(check-sat)
