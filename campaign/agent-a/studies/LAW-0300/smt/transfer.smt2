; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun h () Real)
(declare-fun z () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (> t 0.0))
(assert
 (<= (* (* x t) (- 1.0 (* y t))) (+ z (* t h))))
(assert
 (< h (- (* x (- 1.0 (* y t))) (/ z t))))
(check-sat)
