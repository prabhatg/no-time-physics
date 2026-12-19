; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun c () Real)
(declare-fun b () Real)
(assert
 (>= a 1.0))
(assert
 (<= a (+ b c)))
(assert
 (let ((?x116 (* 2.0 b)))
 (< ?x116 1.0)))
(assert
 (let ((?x166 (* 2.0 c)))
(< ?x166 1.0)))
(check-sat)
