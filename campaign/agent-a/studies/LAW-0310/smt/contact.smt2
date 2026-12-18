; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun k () Real)
(declare-fun w () Real)
(assert
 (= b 10.0))
(assert
 (= k 31.0))
(assert
 (= (/ 1.0 3.0) w))
(assert
 (< (- (* (* 2.0 k) b) (* (* (* 2.0 k) k) w)) 0.0))
(check-sat)
