; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (and (distinct (- (- (* (* 2.0 x) y) (* x x)) (* y y)) (- (^ (- x y) 2.0))) true))
(check-sat)
