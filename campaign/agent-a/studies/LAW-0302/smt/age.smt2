; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(declare-fun c () Real)
(assert
 (>= r 1.0))
(assert
 (> c 0.0))
(assert
 (= c (* (* c r) r)))
(assert
 (and (distinct r 1.0) true))
(check-sat)
