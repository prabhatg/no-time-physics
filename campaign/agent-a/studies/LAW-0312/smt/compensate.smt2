; benchmark generated from python API
(set-info :status unknown)
(declare-fun d () Real)
(declare-fun x () Real)
(assert
 (> d 0.0))
(assert
 (> x 0.0))
(assert
 (< x 1.0))
(assert
 (>= (* 2.0 (- 1.0 (* d (- 1.0 x)))) (- 2.0 (* d (- 1.0 (* x x))))))
(check-sat)
