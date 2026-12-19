; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(declare-fun a () Real)
(declare-fun e () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(assert
 (> r 0.0))
(assert
 (> a 0.0))
(assert
 (>= e 0.0))
(assert
 (= (* r (- c b)) (* (- a) e)))
(assert
 (> c b))
(check-sat)
