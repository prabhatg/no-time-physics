; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun u () Real)
(assert
 (= x 1.0))
(assert
 (= y (- 1.0)))
(assert
 (= (/ 1.0 2.0) u))
(assert
 (= (+ (* u x) (* (- 1.0 u) y)) 0.0))
(assert
 (= (+ (* (* u x) x) (* (* (- 1.0 u) y) y)) 1.0))
(check-sat)
