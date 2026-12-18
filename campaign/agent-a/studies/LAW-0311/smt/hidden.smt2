; benchmark generated from python API
(set-info :status unknown)
(declare-fun z () Real)
(declare-fun r () Real)
(assert
 (>= z 1.0))
(assert
 (= (* (* r (+ (+ (* z z) 1.0) z)) (+ z 2.0)) (+ (+ (* z z) 2.0) (* 2.0 z))))
(assert
 (or (< (* (* 9.0 z) r) 1.0) (> (* z r) 5.0)))
(check-sat)
