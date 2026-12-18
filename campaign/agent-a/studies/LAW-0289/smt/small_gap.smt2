; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun g () Real)
(assert
 (= (/ 3.0 4.0) x))
(assert
 (= g 1.0))
(assert
 (< (/ g 12.0) (* x (- 1.0 x))))
(check-sat)
