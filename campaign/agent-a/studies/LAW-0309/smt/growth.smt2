; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun d () Real)
(declare-fun c () Real)
(assert
 (= (+ a b) 1.0))
(assert
 (= (+ c d) 1.0))
(assert
 (and (distinct (+ (+ (+ (* a c) (* a d)) (* b c)) (* b d)) 1.0) true))
(check-sat)
