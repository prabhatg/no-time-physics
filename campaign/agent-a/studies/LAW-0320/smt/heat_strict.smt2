; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun w () Real)
(declare-fun v () Real)
(assert
 (= a 1.0))
(assert
 (= b 2.0))
(assert
 (= w 1.0))
(assert
 (= v 1.0))
(assert
 (< (* (* (^ (+ w v) 2.0) a) b) (* (+ (* w a) (* v b)) (+ (* w b) (* v a)))))
(check-sat)
