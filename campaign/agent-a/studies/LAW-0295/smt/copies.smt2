; benchmark generated from python API
(set-info :status unknown)
(declare-fun n () Real)
(declare-fun f () Real)
(declare-fun g () Real)
(assert
 (>= n 0.0))
(assert
 (> f 0.0))
(assert
 (< g 0.0))
(assert
 (= f (* n g)))
(check-sat)
