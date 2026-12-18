; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (= (* t 3.0) 2.0))
(assert
 (= b 0.0))
(assert
 (= a 1.0))
(assert
 (> (* (* (* t t) t) a) (* b (- 1.0 (^ (- 1.0 t) 3.0)))))
(check-sat)
