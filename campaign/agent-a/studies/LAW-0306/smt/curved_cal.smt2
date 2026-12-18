; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(declare-fun u () Real)
(assert
 (= x 1.0))
(assert
 (= (* 6.0 y) 1.0))
(assert
 (= z (/ 21.0 25.0)))
(assert
 (= u (/ 1.0 2.0)))
(assert
 (= (+ x (* (/ 12.0 25.0) y)) (+ z (* (/ 12.0 25.0) u))))
(check-sat)
