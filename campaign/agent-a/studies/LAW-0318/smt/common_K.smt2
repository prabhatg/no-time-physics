; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun a () Real)
(declare-fun d () Real)
(declare-fun b () Real)
(declare-fun f () Real)
(declare-fun e () Real)
(assert
 (<= a c))
(assert
 (<= b d))
(assert
 (= a (- (+ d e) f)))
(assert
 (= c (- (+ b e) f)))
(assert
 (and (distinct a c) true))
(check-sat)
