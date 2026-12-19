; benchmark generated from python API
(set-info :status unknown)
(declare-fun v () Real)
(declare-fun w () Real)
(assert
 (> v 0.0))
(assert
 (= w v))
(assert
 (let ((?x2219 (* 27.0 v)))
(= (* 5.0 w) ?x2219)))
(check-sat)
