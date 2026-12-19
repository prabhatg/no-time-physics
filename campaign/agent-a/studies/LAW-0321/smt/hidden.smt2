; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= (/ 3.0 5.0) a))
(assert
 (= x (+ 1.0 (/ a 4.0))))
(assert
 (= y (- 1.0 (/ a 4.0))))
(assert
 (> x 1.0))
(assert
 (< y 1.0))
(check-sat)
