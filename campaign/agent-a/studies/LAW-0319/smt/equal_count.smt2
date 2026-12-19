; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun t () Real)
(declare-fun u () Real)
(assert
 (= r 48.0))
(assert
 (= a 8.0))
(assert
 (= b 12.0))
(assert
 (= (/ 3.0 2.0) t))
(assert
 (= u 1.0))
(assert
 (= (* (* r a) t) (* (* r b) u)))
(assert
 (and (distinct t u) true))
(check-sat)
