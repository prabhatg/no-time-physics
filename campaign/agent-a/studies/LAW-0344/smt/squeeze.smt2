; benchmark generated from python API
(set-info :status unknown)
(declare-fun z () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (= (/ 1.0 4.0) (- (* x y) (* z z))))
(assert
 (= (/ 1.0 200.0) x))
(assert
 (> y 10.0))
(assert
 (= z 0.0))
(check-sat)
