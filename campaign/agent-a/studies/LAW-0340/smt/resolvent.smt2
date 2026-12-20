; benchmark generated from python API
(set-info :status unknown)
(declare-fun n () Real)
(declare-fun e () Real)
(declare-fun x () Real)
(declare-fun a () Real)
(assert
 (> n 0.0))
(assert
 (>= e 0.0))
(assert
 (let ((?x25 (* e n)))
 (< ?x25 1.0)))
(assert
 (>= x 0.0))
(assert
 (>= a 0.0))
(assert
 (<= x (+ a (* (* n x) e))))
(assert
 (> (* x (- 1.0 (* n e))) a))
(check-sat)
