; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun c () Real)
(declare-fun d () Real)
(assert
 (= a b))
(assert
 (= b c))
(assert
 (= c d))
(assert
 (and (distinct (- (+ (- a b) c) d) 0.0) true))
(check-sat)
