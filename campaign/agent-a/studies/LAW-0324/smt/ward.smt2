; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun r () Real)
(declare-fun e () Real)
(assert
 (and (distinct (- (* (* e (^ r 2.0)) x) (* r (* (* e r) x))) 0.0) true))
(check-sat)
