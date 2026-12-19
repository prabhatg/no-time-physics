; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun k () Real)
(declare-fun y () Real)
(assert
 (< x 1.0))
(assert
 (> x (- 1.0)))
(assert
 (> k 0.0))
(assert
 (= (* y (+ (* (+ 1.0 x) k) (- 1.0 x))) (- (* (+ 1.0 x) k) (- 1.0 x))))
(assert
 (or (<= y (- 1.0)) (>= y 1.0)))
(check-sat)
