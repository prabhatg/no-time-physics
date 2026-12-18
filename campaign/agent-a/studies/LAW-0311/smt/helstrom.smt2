; benchmark generated from python API
(set-info :status unknown)
(declare-fun s () Real)
(declare-fun r () Real)
(assert
 (>= s 0.0))
(assert
 (<= s 1.0))
(assert
 (= r (- 1.0 (* s s))))
(assert
 (< (* 2.0 (- 1.0 s)) r))
(check-sat)
