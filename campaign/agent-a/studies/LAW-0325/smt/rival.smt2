; benchmark generated from python API
(set-info :status unknown)
(declare-fun z () Real)
(assert
 (>= z 0.0))
(assert
 (< z 1.0))
(assert
 (let ((?x41 (- (- (* 3.0 (- (* (* 2.0 z) z) 1.0)) (* 2.0 z)) (- (* 4.0 (^ z 3.0)) (* 3.0 z)))))
(>= ?x41 0.0)))
(check-sat)
