; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(declare-fun s () Real)
(assert
 (let ((?x24 (* 10000.0 r)))
 (> ?x24 3276.0)))
(assert
 (let ((?x24 (* 10000.0 r)))
 (< ?x24 3277.0)))
(assert
 (let ((?x39 (* 10000.0 s)))
 (> ?x39 (- 220.0))))
(assert
 (let ((?x39 (* 10000.0 s)))
 (< ?x39 (- 219.0))))
(assert
 (let ((?x43 (* r s)))
(< ?x43 0.0)))
(check-sat)
