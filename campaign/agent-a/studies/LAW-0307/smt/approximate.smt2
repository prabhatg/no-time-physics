; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> x 0.0))
(assert
 (< x (/ 1.0 1000.0)))
(assert
 (= x (/ 1.0 10000.0)))
(assert
 (= y 1.0))
(assert
 (<= (* x y) (/ 1.0 1000.0)))
(assert
 (let ((?x159 (* y y)))
(> ?x159 (/ 1.0 2.0))))
(check-sat)
