; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun u () Real)
(declare-fun v () Real)
(assert
 (= (* x x) 1.0))
(assert
 (= (* y y) 1.0))
(assert
 (= (* u u) 1.0))
(assert
 (= (* v v) 1.0))
(assert
 (> (+ (* x (+ u v)) (* y (- u v))) 2.0))
(check-sat)
