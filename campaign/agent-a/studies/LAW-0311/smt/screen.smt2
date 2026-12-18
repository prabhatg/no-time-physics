; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun q () Real)
(declare-fun v () Real)
(declare-fun u () Real)
(declare-fun r () Real)
(assert
 (> p 0.0))
(assert
 (> q 0.0))
(assert
 (> u v))
(assert
 (= (* r (+ p q)) (+ (* p u) (* q v))))
(assert
 (or (<= r v) (>= r u)))
(check-sat)
