; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(declare-fun w () Real)
(declare-fun q () Real)
(assert
 (>= r 0.0))
(assert
 (>= w 0.0))
(assert
 (let ((?x46 (+ 1.0 (* q (+ 1.0 (* 3.0 r))))))
 (> ?x46 0.0)))
(assert
 (<= (+ (+ 1.0 (* q (+ 1.0 (* 3.0 r)))) (* r w)) 0.0))
(check-sat)
