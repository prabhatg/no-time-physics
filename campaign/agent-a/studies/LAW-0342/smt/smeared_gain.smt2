; benchmark generated from python API
(set-info :status unknown)
(declare-fun m () Real)
(declare-fun a () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> m 0.0))
(assert
 (< a 0.0))
(assert
 (= (* (+ 1.0 m) x) 1.0))
(assert
 (= (* (+ 1.0 m) y) (* a x)))
(assert
 (< y (- 100.0)))
(check-sat)
