; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Real)
(declare-fun e () Real)
(declare-fun d () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun c () Real)
(assert
 (> k 0.0))
(assert
 (= (+ a b) (+ (+ d e) k)))
(assert
 (= (- a b) (+ (- d e) k)))
(assert
 (= (+ a c) d))
(assert
 (= (- a c) d))
(check-sat)
