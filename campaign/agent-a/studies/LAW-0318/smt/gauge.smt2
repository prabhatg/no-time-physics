; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun d () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (and (distinct (- (+ (- a b) b) c) (- (+ (- a d) d) c)) true))
(check-sat)
