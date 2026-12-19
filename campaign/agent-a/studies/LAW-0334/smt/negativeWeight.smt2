; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun p () Real)
(declare-fun r () Real)
(assert
 (> p x))
(assert
 (> x 0.0))
(assert
 (= (* r (- p x)) (- x)))
(assert
 (< r 0.0))
(check-sat)
