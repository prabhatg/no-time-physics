; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun s () Real)
(assert
 (> a 0.0))
(assert
 (> b a))
(assert
 (> s 0.0))
(assert
 (>= (* (* (^ (- a b) 3.0) (^ s 4.0)) (+ a b)) 0.0))
(check-sat)
