; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun g () Real)
(assert
 (= g (+ (+ 1.0 (/ 1.0 9.0)) (* 3.0 x))))
(assert
 (= g 1.0))
(check-sat)
