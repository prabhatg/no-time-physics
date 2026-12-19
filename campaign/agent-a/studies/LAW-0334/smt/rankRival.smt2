; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun r () Real)
(declare-fun s () Real)
(assert
 (= x 2.0))
(assert
 (= y 1.0))
(assert
 (> r 0.0))
(assert
 (> s 0.0))
(assert
 (= (* (* x x) r) (* (* y y) s)))
(assert
 (and (distinct r s) true))
(check-sat)
