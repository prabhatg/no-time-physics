; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(declare-fun a () Real)
(declare-fun e () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(assert
 (= r 6.0))
(assert
 (= a 1.0))
(assert
 (= (* 10.0 e) (- 1.0)))
(assert
 (= (* r (- c b)) (* (- a) e)))
(assert
 (> c b))
(assert
 (= (/ 1.0 3.0) b))
(check-sat)
