; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (= (+ (* 2.0 a) (* 3.0 b)) 2.0))
(assert
 (= (+ a (* 2.0 b)) 0.0))
(assert
 (or (and (distinct a 4.0) true) (and (distinct b (- 2.0)) true)))
(check-sat)
