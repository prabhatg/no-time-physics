; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= (/ 1.0 2.0) p))
(assert
 (= x 1.0))
(assert
 (= y 4.0))
(assert
 (> (^ (+ x y) 2.0) (* (* 4.0 x) y)))
(check-sat)
