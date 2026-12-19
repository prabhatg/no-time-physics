; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Real)
(declare-fun b () Real)
(assert
 (= (/ 1.0 4.0) k))
(assert
 (= b (- 1.0)))
(assert
 (< (/ (- 1.0 (* b k)) 2.0) (/ (- 1.0 b) 2.0)))
(check-sat)
