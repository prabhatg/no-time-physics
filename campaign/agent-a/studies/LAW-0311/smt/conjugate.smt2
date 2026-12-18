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
 (= z (- 1.0)))
(assert
 (= (+ (* x x) (* y y)) 1.0))
(assert
 (= (+ (* x x) (* z z)) 1.0))
(check-sat)
