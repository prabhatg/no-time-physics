; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun v () Real)
(declare-fun t () Real)
(declare-fun x () Real)
(assert
 (> p 0.0))
(assert
 (<= (* (* (* 2.0 p) t) t) v))
(assert
 (<= (* x x) 1.0))
(assert
 (> (* (* 2.0 p) (^ (* x t) 2.0)) v))
(check-sat)
