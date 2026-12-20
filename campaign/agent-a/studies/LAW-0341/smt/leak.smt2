; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(assert
 (= x 0.0))
(assert
 (= y 1.0))
(assert
 (= (/ 1.0 100.0) z))
(assert
 (> (^ (+ x (* z y)) 2.0) 0.0))
(check-sat)
