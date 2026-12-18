; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Real)
(declare-fun v () Real)
(assert
 (= k 2.0))
(assert
 (= v (/ 1.0 2.0)))
(assert
 (let ((?x36 (* k v)))
(>= ?x36 (* 2.0 (- k 1.0)))))
(check-sat)
