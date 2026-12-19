; benchmark generated from python API
(set-info :status unknown)
(declare-fun d () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(declare-fun a () Real)
(assert
 (and (distinct (+ (- (- (* a b) (* a d)) (* c b)) (* c d)) (* (- a c) (- b d))) true))
(check-sat)
