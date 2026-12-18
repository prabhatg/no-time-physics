; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun z () Real)
(declare-fun x () Real)
(assert
 (let ((?x31 (* 2.0 x)))
 (< ?x31 (/ (- z y) 10.0))))
(assert
 (<= (- (- (- z x) y) x) (/ (* 9.0 (- z y)) 10.0)))
(check-sat)
