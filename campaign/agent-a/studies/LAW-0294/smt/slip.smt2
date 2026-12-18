; benchmark generated from python API
(set-info :status unknown)
(declare-fun m () Real)
(declare-fun g () Real)
(declare-fun k () Real)
(declare-fun c () Real)
(declare-fun u () Real)
(declare-fun v () Real)
(assert
 (> m 0.0))
(assert
 (> g 0.0))
(assert
 (> k 0.0))
(assert
 (> c 0.0))
(assert
 (> u 0.0))
(assert
 (= (* (* 3.0 (+ m (* c k))) (- v u)) (* (* (* g g) k) u)))
(assert
 (<= v u))
(check-sat)
