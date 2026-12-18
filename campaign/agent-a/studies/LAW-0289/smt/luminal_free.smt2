; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun g () Real)
(declare-fun a () Real)
(assert
 (= x 1.0))
(assert
 (= g 3.0))
(assert
 (= a 0.0))
(assert
 (<= (* g a) (* x (- 1.0 x))))
(check-sat)
