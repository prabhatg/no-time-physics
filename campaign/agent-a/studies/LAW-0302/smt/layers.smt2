; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (= (+ a (/ b 2.0)) 1.0))
(assert
 (= (+ a b) (- 1.0)))
(assert
 (or (and (distinct a 3.0) true) (and (distinct b (- 4.0)) true)))
(check-sat)
