; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun x () Real)
(declare-fun c () Real)
(declare-fun y () Real)
(assert
 (> b 0.0))
(assert
 (= (* (* 2.0 c) b) x))
(assert
 (= y (- (* (* 2.0 c) x) b)))
(assert
 (and (distinct y (* (- (* (* 4.0 c) c) 1.0) b)) true))
(check-sat)
