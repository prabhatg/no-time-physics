; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun q () Real)
(assert
 (= (/ 1.0 2.0) p))
(assert
 (= q 0.0))
(assert
 (= (/ 1.0 2.0) (* (* 2.0 p) (- 1.0 p))))
(assert
 (and (distinct q p) true))
(check-sat)
