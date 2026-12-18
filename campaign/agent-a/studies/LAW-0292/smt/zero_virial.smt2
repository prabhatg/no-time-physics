; benchmark generated from python API
(set-info :status unknown)
(declare-fun s () Real)
(declare-fun t () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (= (+ (* 2.0 t) s) 0.0))
(assert
 (= (+ t s) (- b)))
(assert
 (> b 0.0))
(assert
 (and (distinct a 1.0) true))
(check-sat)
