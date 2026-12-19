; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun m () Real)
(assert
 (>= a 0.0))
(assert
 (>= b 0.0))
(assert
 (> m 0.0))
(assert
 (let ((?x90 (* b m)))
 (>= ?x90 a)))
(assert
 (let ((?x86 (* a a)))
(> ?x86 (* (* (* b b) m) m))))
(check-sat)
