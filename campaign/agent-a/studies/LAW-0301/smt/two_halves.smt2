; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (> a 0.0))
(assert
 (> b a))
(assert
 (>= (/ (- a b) (+ a b)) 0.0))
(check-sat)
