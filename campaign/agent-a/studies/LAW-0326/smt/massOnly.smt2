; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(declare-fun t () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (= r 0.0))
(assert
 (= t 1.0))
(assert
 (= y r))
(assert
 (= x (- (- r) t)))
(assert
 (and (distinct x 0.0) true))
(check-sat)
