; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(assert
 (= a 1.0))
(assert
 (= (+ (+ a c) b) 0.0))
(assert
 (= (- (+ a c) b) 0.0))
(check-sat)
