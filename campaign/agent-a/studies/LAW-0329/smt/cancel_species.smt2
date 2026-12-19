; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= x 2.0))
(assert
 (= y (- 2.0)))
(assert
 (= (+ (^ x 3.0) (^ y 3.0)) 0.0))
(assert
 (> (+ (* x x) (* y y)) 0.0))
(check-sat)
