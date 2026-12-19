; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun d () Real)
(declare-fun c () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (= a b))
(assert
 (= c d))
(assert
 (= x y))
(assert
 (and (distinct (/ (- a (* (* 2.0 x) c)) 2.0) (/ (- b (* (* 2.0 y) d)) 2.0)) true))
(check-sat)
