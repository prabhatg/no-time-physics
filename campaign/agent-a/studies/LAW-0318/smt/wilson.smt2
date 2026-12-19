; benchmark generated from python API
(set-info :status unknown)
(declare-fun d () Real)
(declare-fun c () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (= (- (- (+ a b) c) d) 1.0))
(assert
 (= c 0.0))
(assert
 (= d 0.0))
(check-sat)
