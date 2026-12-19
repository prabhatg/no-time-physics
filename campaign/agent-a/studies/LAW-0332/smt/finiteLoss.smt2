; benchmark generated from python API
(set-info :status unknown)
(declare-fun w () Real)
(declare-fun v () Real)
(declare-fun k () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (>= w 0.0))
(assert
 (>= v 0.0))
(assert
 (< (+ (+ k (* (* w x) x)) (* (* v y) y)) k))
(check-sat)
