; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun x () Real)
(declare-fun q () Real)
(declare-fun y () Real)
(assert
 (= x (- a (* (* 6.0 b) c))))
(assert
 (= y (- x (* 4.0 q))))
(assert
 (> q 0.0))
(assert
 (and (distinct y x) true))
(check-sat)
