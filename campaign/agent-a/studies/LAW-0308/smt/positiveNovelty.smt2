; benchmark generated from python API
(set-info :status unknown)
(declare-fun s () Real)
(declare-fun t () Real)
(declare-fun x () Real)
(assert
 (> s 0.0))
(assert
 (> t 0.0))
(assert
 (< x 1.0))
(assert
 (= (* (* (* 2.0 s) t) (- 1.0 x)) 0.0))
(check-sat)
