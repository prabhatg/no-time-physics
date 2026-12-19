; benchmark generated from python API
(set-info :status unknown)
(declare-fun z () Real)
(declare-fun a () Real)
(assert
 (= (/ 40.0 41.0) z))
(assert
 (let ((?x41 (- (- (* 3.0 (- (* (* 2.0 z) z) 1.0)) (* 2.0 z)) (- (* 4.0 (^ z 3.0)) (* 3.0 z)))))
 (= a (* (/ 2.0 9.0) ?x41))))
(assert
 (< a 0.0))
(check-sat)
