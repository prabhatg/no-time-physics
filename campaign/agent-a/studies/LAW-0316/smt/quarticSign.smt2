; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Real)
(declare-fun d () Real)
(assert
 (let ((?x250 (- (^ (+ (* (- k) d) (* k k)) 2.0) (^ (- (* (- k) d) (* k k)) 2.0))))
(and (distinct ?x250 (* (* (- 4.0) d) (^ k 3.0))) true)))
(check-sat)
