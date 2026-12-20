; benchmark generated from python API
(set-info :status unknown)
(declare-fun s () Real)
(declare-fun r () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (and (distinct r s) true))
(assert
 (= (+ x (/ r 6.0)) (+ y (/ r 2.0))))
(assert
 (= (+ x (/ s 6.0)) (+ y (/ s 2.0))))
(check-sat)
