; benchmark generated from python API
(set-info :status unknown)
(declare-fun g () Real)
(declare-fun x () Real)
(assert
 (> g 0.0))
(assert
 (< g 1.0))
(assert
 (> x 0.0))
(assert
 (let ((?x28 (* x x)))
 (= ?x28 (+ 1.0 g))))
(assert
 (<= x 1.0))
(check-sat)
