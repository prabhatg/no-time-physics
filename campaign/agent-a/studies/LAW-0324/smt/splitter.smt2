; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(declare-fun s () Real)
(declare-fun b () Real)
(assert
 (> r 0.0))
(assert
 (> s 0.0))
(assert
 (<= (* s (^ (/ r 2.0) 2.0)) (* r b)))
(assert
 (let ((?x31 (* r s)))
(let ((?x38 (* 4.0 b)))
(< ?x38 ?x31))))
(check-sat)
