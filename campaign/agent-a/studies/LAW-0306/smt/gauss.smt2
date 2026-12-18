; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun z () Real)
(declare-fun y () Real)
(assert
 (and (distinct (+ (- (+ y 1.0) x) (- (- z y) 1.0)) (- z x)) true))
(check-sat)
