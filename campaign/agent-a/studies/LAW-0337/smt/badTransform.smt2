; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun c () Real)
(assert
 (and (distinct (/ (* 3.0 (^ (+ a c) 2.0)) 4.0) (* (* 3.0 a) a)) true))
(check-sat)
