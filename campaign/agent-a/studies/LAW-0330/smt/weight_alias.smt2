; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun p () Real)
(declare-fun q () Real)
(assert
 (= x 0.0))
(assert
 (= (/ 1.0 3.0) y))
(assert
 (= p 1.0))
(assert
 (= q (- 1.0)))
(assert
 (= (* p (- 1.0 (* 6.0 x))) (* q (- 1.0 (* 6.0 y)))))
(check-sat)
