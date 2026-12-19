; benchmark generated from python API
(set-info :status unknown)
(declare-fun z () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (>= z 0.0))
(assert
 (= (* y (+ 1.0 (* 3.0 z))) z))
(assert
 (= x (+ (- y) (/ z (^ (+ 1.0 (* 3.0 z)) 2.0)))))
(assert
 (and (distinct x (* (* (- 3.0) y) y)) true))
(check-sat)
