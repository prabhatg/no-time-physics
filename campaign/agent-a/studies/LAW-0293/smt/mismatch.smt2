; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun u () Real)
(declare-fun b () Real)
(assert
 (> a 0.0))
(assert
 (> u 0.0))
(assert
 (let ((?x61 (* (* (* 12.0 a) u) (- (* a (- 1.0 (* 3.0 u))) b))))
(> ?x61 (^ (- a b) 2.0))))
(check-sat)
