; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun v () Real)
(declare-fun u () Real)
(assert
 (= x 1.0))
(assert
 (= y 2.0))
(assert
 (= (* (* x x) u) (* (* y y) v)))
(assert
 (> u 0.0))
(assert
 (> v 0.0))
(check-sat)
