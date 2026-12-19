; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun t () Real)
(declare-fun u () Real)
(declare-fun v () Real)
(assert
 (> c 0.0))
(assert
 (and (distinct t 0.0) true))
(assert
 (= u (* (* 4.0 t) c)))
(assert
 (= v (* (* 8.0 t) c)))
(assert
 (let (($x38 (= u 0.0)))
(or (and (distinct v (* 2.0 u)) true) $x38)))
(check-sat)
