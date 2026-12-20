; benchmark generated from python API
(set-info :status unknown)
(declare-fun v () Real)
(declare-fun s () Real)
(assert
 (> v 0.0))
(assert
 (= s (/ (* 5.0 v) 8.0)))
(assert
 (and (distinct (/ (* s 4.0) 5.0) (/ v 2.0)) true))
(check-sat)
