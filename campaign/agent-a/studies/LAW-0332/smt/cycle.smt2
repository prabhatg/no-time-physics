; benchmark generated from python API
(set-info :status unknown)
(declare-fun w () Real)
(declare-fun v () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (>= w 0.0))
(assert
 (>= v 0.0))
(assert
 (let ((?x76 (+ (* (* (* (* (* 4.0 w) x) x) y) y) (* (* (* (* (* 4.0 v) a) a) b) b))))
(< ?x76 0.0)))
(check-sat)
