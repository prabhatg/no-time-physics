; benchmark generated from python API
(set-info :status unknown)
(declare-fun h () Real)
(declare-fun s () Real)
(declare-fun x () Real)
(declare-fun b () Real)
(declare-fun y () Real)
(declare-fun a () Real)
(assert
 (= (+ (* a y) (* b x)) (* (- s) h)))
(assert
 (> h 0.0))
(assert
 (and (distinct s 0.0) true))
(assert
 (= x 0.0))
(assert
 (= y 0.0))
(check-sat)
