; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun e () Real)
(declare-fun r () Real)
(declare-fun s () Real)
(assert
 (> c 0.0))
(assert
 (>= e 0.0))
(assert
 (= (* r c) 1.0))
(assert
 (= (* (+ e c) s) (+ 1.0 (* e r))))
(assert
 (and (distinct s r) true))
(check-sat)
