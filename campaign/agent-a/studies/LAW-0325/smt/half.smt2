; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(assert
 (= (/ 1.0 2.0) a))
(assert
 (and (distinct (/ 1.0 2.0) (* (* 2.0 a) (- 1.0 a))) true))
(check-sat)
