; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun a () Real)
(assert
 (= (+ x y) 0.0))
(assert
 (= x (- y)))
(assert
 (= a (+ (* x x) (* y y))))
(assert
 (< a 0.0))
(check-sat)
