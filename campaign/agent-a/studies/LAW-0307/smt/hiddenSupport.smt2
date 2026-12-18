; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun s () Real)
(declare-fun t () Real)
(assert
 (= x 1.0))
(assert
 (= y 0.0))
(assert
 (= s (/ 1.0 2.0)))
(assert
 (= t 1.0))
(assert
 (= (+ (* x s) (* y t)) (/ 1.0 2.0)))
(check-sat)
