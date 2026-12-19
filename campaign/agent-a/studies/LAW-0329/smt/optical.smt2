; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun d () Real)
(declare-fun c () Real)
(assert
 (> a 0.0))
(assert
 (> b a))
(assert
 (= x 0.0))
(assert
 (= y 0.0))
(assert
 (and (distinct (- (* (+ (* a c) d) x) (* b y)) 0.0) true))
(check-sat)
