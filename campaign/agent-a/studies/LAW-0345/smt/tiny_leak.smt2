; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun w () Real)
(assert
 (= x 1.0))
(assert
 (= (* 10000000000.0 y) 1.0))
(assert
 (= (* 100000000.0 w) 1.0))
(assert
 (> (+ (- 1.0 w) (/ w y)) 100.0))
(assert
 (> (/ 1.0 1000000.0) (* w (^ (- (* x x) (* y y)) 2.0))))
(check-sat)
