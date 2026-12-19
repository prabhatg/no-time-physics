; benchmark generated from python API
(set-info :status unknown)
(declare-fun L () Real)
(declare-fun b () Real)
(assert
 (let ((?x91 (- (- (* L b) (/ (* b (^ L 2.0)) 2.0)) (/ b 2.0))))
(and (distinct ?x91 (/ (* (- b) (^ (- L 1.0) 2.0)) 2.0)) true)))
(check-sat)
