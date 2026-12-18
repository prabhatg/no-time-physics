; benchmark generated from python API
(set-info :status unknown)
(declare-fun w () Real)
(declare-fun a () Real)
(declare-fun v () Real)
(assert
 (> w 0.0))
(assert
 (<= a 0.0))
(assert
 (let ((?x52 (* 2.0 w)))
 (<= (* v (- ?x52 a)) ?x52)))
(assert
 (> v 1.0))
(check-sat)
