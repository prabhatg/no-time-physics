; benchmark generated from python API
(set-info :status unknown)
(declare-fun z () Real)
(declare-fun x () Real)
(declare-fun r () Real)
(assert
 (= z 1.0))
(assert
 (>= x 0.0))
(assert
 (<= x 1.0))
(assert
 (>= r 0.0))
(assert
 (>= (/ 51.0 100.0) r))
(assert
 (>= (* (+ 1.0 x) r) 1.0))
(assert
 (let ((?x35 (* 51.0 x)))
(< ?x35 49.0)))
(check-sat)
