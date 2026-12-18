; benchmark generated from python API
(set-info :status unknown)
(declare-fun g () Real)
(declare-fun v () Real)
(assert
 (> g 0.0))
(assert
 (>= v 0.0))
(assert
 (let ((?x66 (* v v)))
 (= ?x66 (+ 1.0 g))))
(assert
 (<= v 1.0))
(check-sat)
