; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun x () Real)
(assert
 (> c 0.0))
(assert
 (<= c 1.0))
(assert
 (= (* (* 4.0 (+ 1.0 c)) x) 1.0))
(assert
 (<= x 0.0))
(check-sat)
