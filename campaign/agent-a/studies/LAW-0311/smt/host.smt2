; benchmark generated from python API
(set-info :status unknown)
(declare-fun z () Real)
(declare-fun r () Real)
(assert
 (= z 16.0))
(assert
 (= (* (* r (+ (+ (* z z) 1.0) z)) (+ z 2.0)) (+ (+ (* z z) 2.0) (* 2.0 z))))
(assert
 (> (/ 3.0 50.0) r))
(check-sat)
