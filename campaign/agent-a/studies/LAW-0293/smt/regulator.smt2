; benchmark generated from python API
(set-info :status unknown)
(declare-fun s () Real)
(declare-fun a () Real)
(declare-fun t () Real)
(declare-fun b () Real)
(assert
 (> s 0.0))
(assert
 (= (* a 3.0) (* (- 5.0) s)))
(assert
 (= (* b 3.0) (* (- 11.0) t)))
(assert
 (> t 0.0))
(assert
 (= a b))
(check-sat)
