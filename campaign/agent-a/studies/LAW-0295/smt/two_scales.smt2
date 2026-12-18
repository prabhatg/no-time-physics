; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun c () Real)
(declare-fun d () Real)
(declare-fun q () Real)
(declare-fun r () Real)
(assert
 (< a b))
(assert
 (< d c))
(assert
 (> q 0.0))
(assert
 (= (* (* 2.0 q) (- a c)) r))
(assert
 (<= (* (* 2.0 q) (- b d)) r))
(check-sat)
