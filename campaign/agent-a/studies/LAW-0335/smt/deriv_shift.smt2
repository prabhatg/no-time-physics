; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun x () Real)
(declare-fun d () Real)
(declare-fun y () Real)
(assert
 (= x (- a (* (* 6.0 b) c))))
(assert
 (= y (- d (* (* 6.0 b) c))))
(assert
 (and (distinct (- x y) (- a d)) true))
(check-sat)
