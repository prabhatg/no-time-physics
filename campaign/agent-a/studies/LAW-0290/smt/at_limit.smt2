; benchmark generated from python API
(set-info :status unknown)
(declare-fun w () Real)
(declare-fun a () Real)
(declare-fun p () Real)
(assert
 (> w 0.0))
(assert
 (<= a 0.0))
(assert
 (>= p 0.0))
(assert
 (= (- (* 2.0 w) a) (* (* 2.0 w) (- 1.0 p))))
(assert
 (or (and (distinct a 0.0) true) (and (distinct p 0.0) true)))
(check-sat)
