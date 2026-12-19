; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun g () Real)
(assert
 (= (/ 11.0 54.0) a))
(assert
 (= (/ 19.0 108.0) b))
(assert
 (= x 0.0))
(assert
 (and (distinct y x) true))
(assert
 (> g 0.0))
(assert
 (and (distinct g 1.0) true))
(assert
 (= a (* g (- a y))))
(assert
 (= b (* g (- y b))))
(check-sat)
