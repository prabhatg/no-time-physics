; benchmark generated from python API
(set-info :status unknown)
(declare-fun s () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun r () Real)
(assert
 (= (* r (- a b)) s))
(assert
 (and (distinct (* (* r r) (- (* a a) (* b b))) (- (* (* (* 2.0 s) r) a) (* s s))) true))
(check-sat)
