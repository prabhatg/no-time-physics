; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun w () Real)
(assert
 (and (distinct x y) true))
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (= w 0.0))
(assert
 (= (* w x) (* w y)))
(check-sat)
