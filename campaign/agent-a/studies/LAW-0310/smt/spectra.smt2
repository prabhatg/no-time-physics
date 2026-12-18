; benchmark generated from python API
(set-info :status unknown)
(declare-fun d () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (<= x d))
(assert
 (>= y (- 1.0 d)))
(assert
 (< (- y x) (- 1.0 (* 2.0 d))))
(check-sat)
