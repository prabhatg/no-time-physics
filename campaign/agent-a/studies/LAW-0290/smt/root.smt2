; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun c () Real)
(declare-fun b () Real)
(assert
 (<= (/ 67.0 125.0) x))
(assert
 (= (* c (- (* 4.0 x) 2.0)) x))
(assert
 (>= (/ 4.0 15.0) b))
(assert
 (= (+ b c) 4.0))
(check-sat)
