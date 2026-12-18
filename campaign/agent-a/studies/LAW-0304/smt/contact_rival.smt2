; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun c () Real)
(assert
 (= x (/ 591.0 500.0)))
(assert
 (= y (/ 1357.0 1250.0)))
(assert
 (<= (+ x (* (/ 1.0 4.0) c)) (+ y c)))
(assert
 (> c 0.0))
(check-sat)
